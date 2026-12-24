"""글꼴을 이 사이트에 쓰는 글자만 남겨 줄인다. 글을 고쳐 새 글자가 생기면 한 번 돌린다(fonttools, brotli 필요).

    python tools/build.py
    python tools/fonts.py --jua <Jua.ttf> --pretendard <PretendardVariable.woff2>

빠진 글자는 tools/check.py가 찾아 준다. 두 글꼴 모두 SIL Open Font License 1.1이다(src/fonts/의 라이선스).
Pretendard는 이름을 지켜 달라고 적은 글꼴(Reserved Font Name)이라, 줄인 글꼴에는 그 이름을 쓰지 않고 HackNyang Body로 바꾼다.
"""
import argparse
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent


def used():
    text = "".join(p.read_text("utf-8") for p in (ROOT / "_site").rglob("*") if p.suffix in {".html", ".js", ".json"})
    return "".join(sorted({c for c in text if c >= " "} | set(map(chr, range(32, 127))) | set("‘’“”…·×가나다라마바사아자차카타파하년월일")))


def rename(font, name):
    for r in list(font["name"].names):
        if r.nameID in (1, 3, 4, 6, 16, 18, 21, 25):
            font["name"].setName(name.replace(" ", "") if r.nameID in (3, 6, 25) else name, r.nameID, r.platformID, r.platEncID, r.langID)
    return font


def shrink(font, text, out):
    o = subset.Options()
    o.flavor, o.layout_features, o.hinting, o.desubroutinize = "woff2", ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk"], False, True
    s = subset.Subsetter(o)
    s.populate(text=text)
    s.subset(font)
    font.flavor = "woff2"
    font.save(out)
    print(out.name, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--jua", type=Path, required=True)
    p.add_argument("--pretendard", type=Path, required=True)
    a = p.parse_args()
    text = used()
    (ROOT / "src/fonts/glyphs.txt").write_text(text, "utf-8", newline="\n")  # tools/check.py가 빠진 글자를 찾을 때 본다
    shrink(TTFont(a.jua), text, ROOT / "src/fonts/jua.woff2")
    shrink(rename(instancer.instantiateVariableFont(TTFont(a.pretendard), {"wght": (400, 700)}), "HackNyang Body"), text, ROOT / "src/fonts/body.woff2")
