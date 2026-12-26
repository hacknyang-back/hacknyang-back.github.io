"""글꼴을 이 사이트에 쓰는 글자만 남겨 줄인다. 글을 고쳐 새 글자가 생기면 한 번 돌린다(fonttools, brotli 필요).

    python tools/build.py
    python tools/fonts.py --jua <Jua.ttf> --pretendard <PretendardVariable.woff2> --mplus <MPLUSRounded1c-ExtraBold.ttf>
    python tools/build.py

빠진 글자는 tools/check.py가 찾아 준다. 어느 파일에 어떤 글자를 넣는지는 tools/glyphs.py가 정한다.
세 글꼴 모두 SIL Open Font License 1.1이다(src/fonts/의 라이선스). 상업용으로도 쓸 수 있고, 라이선스 글을 함께 두어야 한다.
Pretendard는 이름을 지켜 달라고 적은 글꼴(Reserved Font Name)이라, 줄인 글꼴에는 그 이름을 쓰지 않고 HackNyang Body로 바꾼다.
"""
import argparse
import json
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

from glyphs import wanted

ROOT = Path(__file__).resolve().parent.parent


def rename(font, name):
    for r in list(font["name"].names):
        if r.nameID in (1, 3, 4, 6, 16, 18, 21, 25):
            font["name"].setName(name.replace(" ", "") if r.nameID in (3, 6, 25) else name, r.nameID, r.platformID, r.platEncID, r.langID)
    return font


def shrink(font, letters, out):
    none = "".join(sorted(c for c in letters if ord(c) not in font.getBestCmap()))
    o = subset.Options()
    o.flavor, o.layout_features, o.hinting, o.desubroutinize = "woff2", ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk"], False, True
    s = subset.Subsetter(o)
    s.populate(text="".join(letters))
    s.subset(font)
    font.flavor = "woff2"
    font.save(out)
    print(f"{out.name} 글자 {len(letters)}개, {out.stat().st_size / 1024:.0f} KB" + (f", 이 글꼴에 없는 글자 {none}" if none else ""))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for name in ("--jua", "--pretendard", "--mplus"):
        p.add_argument(name, type=Path, required=True)
    a = p.parse_args()
    body = lambda: rename(instancer.instantiateVariableFont(TTFont(a.pretendard), {"wght": (400, 700)}), "HackNyang Body")
    source = {"body": body, "body-ru": body, "jua": lambda: TTFont(a.jua), "mark": lambda: TTFont(a.jua), "round": lambda: TTFont(a.mplus), "round-ja": lambda: TTFont(a.mplus)}
    sets = wanted()
    for name, letters in sets.items():
        shrink(source[name](), letters, ROOT / f"src/fonts/{name}.woff2")
    (ROOT / "src/fonts/glyphs.json").write_text(json.dumps({k: "".join(sorted(v)) for k, v in sets.items()}, ensure_ascii=False, indent=1) + "\n", "utf-8", newline="\n")  # tools/check.py가 빠진 글자를 찾을 때 본다
