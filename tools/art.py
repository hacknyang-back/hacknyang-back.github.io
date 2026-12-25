"""그림 준비. 사이트를 만들 때는 필요 없고, 그림을 바꿀 때만 한 번 돌린다(Pillow 필요).

    python tools/art.py shots --repos <공개 저장소들을 받아 둔 폴더>
    python tools/art.py share        새 사무실에서 공유 그림을 자른다

사무실과 냥이의 얼굴, 자리 그림은 tools/office.py가 만든다. 냥이를 새로 그리거나 고치지 않는다.
"""
import argparse
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent


def share():
    """공유 그림(카카오톡, 메신저): 건물 전체가 들어가게 자른 사무실"""
    base = Image.open(ROOT / "src/office/base-3952.webp").convert("RGB")
    base.crop((556, 100, 556 + 3000, 100 + 1575)).resize((1200, 630), Image.LANCZOS).save(ROOT / "src/img/share.jpg", quality=86, optimize=True)


def shots(repos):
    """화면 그림: 제품 저장소의 README에 이미 공개된 것만. 목록은 content/cats.json의 shots."""
    out = ROOT / "src/img/shot"
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads((ROOT / "content/cats.json").read_text("utf-8"))
    for cat in data["cats"] + data["others"]:
        for i, s in enumerate(cat.get("shots", []), 1):
            path = repos / cat["repo"] / s["src"]
            if not path.exists():  # 받아 두지 않은 저장소의 그림은 그대로 둔다
                continue
            im = Image.open(path).convert("RGB")
            if "crop" in s:
                im = im.crop(s["crop"])
            wide = s.get("wide", 1280)
            if im.width > wide:
                im = im.resize((wide, round(im.height * wide / im.width)), Image.LANCZOS)
            im.save(out / f"{cat['code'].lower()}-{i}.webp", quality=80, method=6)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=["shots", "share"])
    p.add_argument("--repos", type=Path)
    a = p.parse_args()
    share() if a.what == "share" else shots(a.repos)
