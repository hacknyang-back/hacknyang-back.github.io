"""공개 릴리스를 읽어 data/releases.json을 만든다. 표준 라이브러리만 쓴다.

    python tools/releases.py

- 방문자의 브라우저는 GitHub에 묻지 않는다. 이 파일이 미리 묻고, 결과만 사이트에 담는다.
- 읽지 못한 저장소는 앞에 알던 값을 그대로 둔다. 앞의 값은 지금 배포된 사이트, 없으면 저장소에 담긴 파일에서 가져온다.
- checked: 모두 읽은 마지막 시각. 하나라도 못 읽으면 바꾸지 않아서, 화면의 "언제 기준"이 거짓이 되지 않는다.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OWNER, FILE = "hacknyang-back", ROOT / "data/releases.json"
LIVE = "https://hacknyang-back.github.io/data/releases.json"


def get(url, token=None):
    head = {"User-Agent": "static-site-build", "Accept": "application/vnd.github+json"}
    if token:
        head["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=20) as r:
        return json.load(r)


def known():
    here = json.loads(FILE.read_text("utf-8")) if FILE.exists() else {"checked": "", "repos": {}}
    if "--local" in sys.argv:
        return here
    try:
        live = get(LIVE)
        if isinstance(live.get("repos"), dict) and live.get("checked", "") > here["checked"]:
            return live
    except (OSError, ValueError):
        pass
    return here


DRC = "Disaster-Recovery-Center-DRC"


def release_data(r):
    return {"version": r["tag_name"], "date": r["published_at"], "url": r["html_url"],
            "files": [{"name": a["name"], "size": a["size"], "url": a["browser_download_url"]}
                      for a in r["assets"]]}


def newest_preview(rows):
    """정식판이 없을 때만 쓴다. 가장 최근에 공개한 시험판을 시험판이라는 표시와 함께 돌려준다."""
    rows = [r for r in rows if r["prerelease"] and not r["draft"]]
    return {**release_data(max(rows, key=lambda r: r["published_at"])), "preview": True} if rows else None


def noah_releases(rows):
    # Latest는 두 플랫폼 중 하나만 가리킨다. 버전 번호 대신 발행 시각으로 비교한다.
    found = {}
    for row in sorted(rows, key=lambda r: r.get("published_at") or "", reverse=True):
        if row["draft"] or row["prerelease"]:
            continue
        for platform, suffix in (("linux", "-linux-amd64.tar.gz"), ("windows", "-windows-amd64.zip")):
            if platform not in found and any(a["name"].endswith(suffix) for a in row["assets"]):
                found[platform] = release_data(row)
    if len(found) != 2:
        raise ValueError("노아의 플랫폼별 공개판을 모두 확인하지 못했습니다")
    return {**found["linux"], "windows": found["windows"]}


def formal(url, token):
    """정식판. 없으면(404) 시험판이라도 찾고, 그것도 없으면 None"""
    try:
        return release_data(get(url + "/latest", token))
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    return newest_preview(get(url + "?per_page=100", token))


def main():
    old, token, repos, missed = known(), os.environ.get("GITHUB_TOKEN"), {}, []
    data = json.loads((ROOT / "content/cats.json").read_text("utf-8"))
    for name in [c["repo"] for c in data["cats"] + data["others"] if c.get("repo")]:
        try:
            url = f"https://api.github.com/repos/{OWNER}/{name}/releases"
            if name == DRC:
                repos[name] = noah_releases(get(url + "?per_page=100", token))
            else:
                repos[name] = formal(url, token)
        except (OSError, ValueError, KeyError):
            missed.append(name)
        if name in missed and name in old["repos"]:
            repos[name] = old["repos"][name]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    FILE.parent.mkdir(exist_ok=True)
    FILE.write_text(json.dumps({"checked": old["checked"] if missed else now, "missed": missed, "repos": repos}, ensure_ascii=False, indent=1) + "\n", "utf-8", newline="\n")
    print(f"{len(set(repos) - set(missed))}곳을 읽음, 못 읽어 앞의 값을 둔 곳: {', '.join(missed) or '없음'}")


if __name__ == "__main__":
    main()
