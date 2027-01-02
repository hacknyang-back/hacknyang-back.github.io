"""올리기 전 검사. 하나라도 걸리면 멈춘다.

    python tools/build.py && python tools/check.py

1. 사이트 안의 링크와 그림이 모두 있는가
2. GitHub 링크가 공개 목록에 있는 저장소만 가리키는가 (목록에 없는 이름은 무조건 막는다)
3. 바깥에서 불러오는 것이 없는가
4. 메일 주소, 내부 IP, 내 컴퓨터의 폴더 이름이 없는가 (페이지와 저장소의 모든 글)
5. 그림에 찍은 기기나 위치 같은 숨은 정보가 없는가
6. 글꼴에 빠진 글자가 없는가
7. 여섯 언어의 쪽이 짝이 맞고, 다른 언어의 쪽에 옮기지 않은 한국어가 남아 있지 않은가
8. 언어 파일의 {name} 같은 자리가 한국어 글과 같은가

공개판 자료 누락은 기본 경고, --strict-releases에서는 오류로 처리한다.
"""
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from coverage_check import gaps, windows_gaps
from glyphs import wanted

ROOT = Path(__file__).resolve().parent.parent
OUT, OWNER, HOME = ROOT / "_site", "hacknyang-back", "https://hacknyang-back.github.io"
TEXT = {".html", ".css", ".js", ".json", ".md", ".py", ".yml", ".xml", ".txt", ".svg", ""}
snapshot = json.loads((ROOT / "data/releases.json").read_text("utf-8"))
RELEASES = snapshot["repos"]
catalog = json.loads((ROOT / "content/cats.json").read_text("utf-8"))
REPO_OF = {c["code"]: c.get("repo") for c in catalog["cats"]}
PUBLIC = {c["repo"] for group in ("cats", "others") for c in catalog[group] if c.get("repo")} | {f"{OWNER}.github.io"}
SECRET = {
    "메일 주소": re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com|v?\d)[\w-]+\.[a-z]{2,}", re.I),
    "내부 IP": re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b"),
    "내 컴퓨터의 폴더": re.compile(r"[A-Z]:[\\/]+Users[\\/]|/home/\w|/Users/\w|AppData"),
    "열쇠나 토큰": re.compile(r"gh[pousr]_\w{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY"),
}
TONGUES = ["ko"] + sorted(f.stem for f in (ROOT / "content").glob("??.json"))
problems = []


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.loads, self.ids, self.text = [], [], set(), []
        self.words, self.other = [], {}  # 사람이 읽거나 듣는 글, 언어 단추가 가리키는 곳

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            if a["id"] in self.ids:
                self.text.append(f"\0같은 id가 두 번: {a['id']}")
            self.ids.add(a["id"])
        for key in ("href", "src", "srcset"):
            if a.get(key):
                (self.links if tag == "a" or a.get("rel") in ("canonical", "alternate") else self.loads).append(a[key])
        if tag == "img" and "alt" not in a:
            self.text.append("\0그림에 alt가 없음: " + a.get("src", ""))
        self.words += [v for k, v in a.items() if v and k in ("alt", "title", "placeholder", "aria-label", "content") or v and k.startswith("data-") and k != "data-face"]
        if tag == "a" and a.get("hreflang"):
            self.other[a["hreflang"]] = a["href"]

    def handle_data(self, data):
        self.words.append(data)


def inside(page, link):
    """사이트 안의 링크가 가리키는 파일과 이름표"""
    path, _, mark = link.removeprefix(HOME).partition("#")
    base = OUT if path.startswith("/") else page.parent
    target = (base / unquote(path).lstrip("/")).resolve() if path else page
    return (target / "index.html" if target.is_dir() else target), mark


pages = {}
for path in OUT.rglob("*.html"):
    pages[path.resolve()] = p = Page()
    p.feed(path.read_text("utf-8"))
for path, p in pages.items():
    name = path.relative_to(OUT.resolve()).as_posix()
    problems += [f"{name}: {t[1:]}" for t in p.text]
    for link in p.links + p.loads:
        parts = urlsplit(link)
        if parts.scheme and not link.startswith(HOME):
            where = parts.path.strip("/").split("/")
            if link in p.loads:
                problems.append(f"{name}: 바깥에서 불러옴 {link}")
            elif parts.netloc != "github.com" or where[0] != OWNER or len(where) > 1 and where[1] not in PUBLIC:
                problems.append(f"{name}: 공개 목록에 없는 바깥 링크 {link}")
            continue
        target, mark = inside(path, link)
        if not target.is_file():
            problems.append(f"{name}: 없는 파일 {link}")
        elif mark and target in pages and mark not in pages[target].ids:
            problems.append(f"{name}: 없는 자리 {link}")

for path, p in pages.items():
    name = path.relative_to(OUT.resolve()).as_posix()
    if name == "404.html":
        continue
    here = name.split("/")[0] if name.split("/")[0] in TONGUES else "ko"
    rest = name if here == "ko" else name.removeprefix(f"{here}/")
    for lang in TONGUES:
        want = rest if lang == "ko" else f"{lang}/{rest}"
        if lang not in p.other or inside(path, p.other[lang])[0] != (OUT / want).resolve():
            problems.append(f"{name}: 언어 단추가 {want}로 가지 않음")
    if here != "ko":
        left = [w for w in p.words if re.search("[가-힣ㄱ-ㅎ]", w) and w not in ("한국어", "언어 Language")]
        problems += [f"{name}: 옮기지 않은 글 {w[:40]}" for w in left]
for lang in TONGUES[1:]:
    words = json.loads((ROOT / f"content/{lang}.json").read_text("utf-8"))
    for ko, other in (words["text"] | words["later"]).items():
        if sorted(re.findall(r"\{\w+\}", ko)) != sorted(re.findall(r"\{\w+\}", other)):
            problems.append(f"content/{lang}.json: 자리가 다름 {ko[:40]}")

listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True).stdout.split("\0")
files = [f for f in OUT.rglob("*") if f.is_file()] + [ROOT / f for f in listed if f and (ROOT / f).is_file()]
for f in files:
    name = f.relative_to(ROOT).as_posix()
    if f.suffix in TEXT and f.name != "check.py" and "LICENSE" not in f.name:
        text = f.read_text("utf-8")
        for what, rule in SECRET.items():
            problems += [f"{name}: {what} {m.group()}" for m in rule.finditer(text)]
        for m in re.finditer(rf"github\.com/{OWNER}/([\w.-]+)", text):
            if m.group(1).rstrip(".").removesuffix(".git") not in PUBLIC:
                problems.append(f"{name}: 공개 목록에 없는 저장소 {m.group(1)}")
        if f.suffix in {".css", ".js"} and OUT in f.parents and re.search(r"url\(\s*[\"']?https?:|@import|fetch\(|XMLHttpRequest|sendBeacon|document\.cookie|localStorage", text):
            problems.append(f"{name}: 바깥 요청이나 저장")
    if f.suffix in {".webp", ".png", ".jpg"}:
        b = f.read_bytes()
        if any(k in b for k in (b"Exif\0", b"EXIF", b"XMP ", b"http://ns.adobe.com/xap", b"tEXt", b"iTXt")):
            problems.append(f"{name}: 그림에 숨은 정보")

have = json.loads((ROOT / "src/fonts/glyphs.json").read_text("utf-8"))
for font, letters in wanted().items():
    if letters - set(have[font]):
        problems.append(f"{font} 글꼴에 없는 글자: {''.join(sorted(letters - set(have[font])))} (tools/fonts.py를 돌리세요)")

for code, repo in REPO_OF.items():
    if not repo:
        continue
    path = ROOT / f"content/deep/{code.lower()}.json"
    detail = json.loads(path.read_text("utf-8")) if path.is_file() else {}
    release = RELEASES.get(repo)
    missing = gaps(release, detail) if release or repo not in RELEASES else []  # 아직 내놓은 버전이 없는 제품은 빠진 것이 아니다
    if code == "DRC":
        missing.extend(windows_gaps(release, detail))
    if repo in snapshot.get("missed", []):
        missing.append("최신 릴리스 조회 실패")
    if missing:
        message = f"{code} {(release or {}).get('version', '?')} 확인 필요: {', '.join(missing)}"
        if "--strict-releases" in sys.argv:
            problems.append(message)
        else:
            print(f"::warning file=content/deep/{code.lower()}.json::{message}")
    variants = [release] if release else []
    if code == "DRC" and (release or {}).get("windows"):
        variants.append(release["windows"])
    for variant in variants:
        expected = f"https://github.com/{OWNER}/{repo}/releases/tag/{variant['version']}"
        if variant.get("url") != expected:
            problems.append(f"{code}: 공개판 주소 불일치")
        for lang in TONGUES:
            page = OUT / ("" if lang == "ko" else lang) / code.lower() / "index.html"
            if page not in pages or expected not in pages[page].links:
                problems.append(f"{code}: {lang} 받기 링크 없음")

if problems:
    print(f"문제 {len(problems)}개", *problems, sep="\n- ")
    sys.exit(1)
print(f"페이지 {len(pages)}장, 링크 {sum(len(p.links) + len(p.loads) for p in pages.values())}개, 파일 {len(files)}개: 문제 없음")
