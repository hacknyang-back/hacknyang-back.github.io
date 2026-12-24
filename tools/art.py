"""그림 준비. 사이트를 만들 때는 필요 없고, 그림을 바꿀 때만 한 번 돌린다(Pillow 필요).

    python tools/art.py faces --repos <공개 저장소들을 받아 둔 폴더> --cards <카드 그림 폴더>
    python tools/art.py shots --repos <공개 저장소들을 받아 둔 폴더>
    python tools/art.py office            사무실 그림에서 냥이의 자리, 발바닥 표시, 공유 그림을 자른다

냥이를 새로 그리거나 고치지 않는다. 있는 그림에서 자르고, 카드의 남색 바탕만 비운다.
"""
import argparse
import json
from collections import deque
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
LAC, DAC = "Linux-Administration-Center-LAC", "Docker-Administration-Center-DAC"
# 냥이: (어디서, 자를 곳, 카드 아래로 튀어나온 배지: 줄의 y와 배지의 네모)
FACES = {
    "prompt": (f"R/{LAC}/docs/brand/prompt.png", (4, 20, 172, 154)),
    "dock": (f"R/{DAC}/apps/web/public/dock-reference.png", None),
    "cube": ("C/card1.png", (1136, 478, 1266, 582)),
    "maestro": ("R/Database-Orchestration-Center-DBOC/dboc/static/brand/hacknyang-dboc-maestro.webp", (152, 34, 530, 300)),
    "aegis": ("C/card1.png", (36, 124, 164, 228)),
    "scout": ("C/card1.png", (590, 124, 718, 228)),
    "sentinel": ("R/Security-Operations-Center-SOC/assets/brand/soc-sentinel-mascot.png", (10, 50, 374, 340)),
    "prism": ("C/sac.png", (50, 30, 424, 352), (326, (267, 194, 417, 345))),
    "loupe": ("C/card1.png", (36, 478, 164, 582)),
    "trace": ("C/card3.png", (1136, 102, 1266, 204)),
    "rescue": ("C/card3.png", (36, 452, 172, 554)),
    "noah": ("C/drc.png", (50, 30, 424, 352), (326, (267, 194, 417, 345))),
    "atlas": ("R/IT-Operations-Center-ITOC/docs/brand/hacknyang-itoc-atlas.png", (100, 40, 690, 560), (524, (444, 334, 652, 545))),
    "access": ("R/Terminal-Access-Center-TAC/assets/mascot.png", None),
    "vault": ("R/Password-Vault-Center-PVC/docs/images/mascot.png", (26, 76, 490, 420)),
    "snap": ("R/SCC/docs/images/snap-512.png", None),
}
NAVY = (8, 20, 38)


def clear(im):
    """가장자리에서 이어진 어두운 바탕을 투명하게. 냥이의 밝은 테두리에서 멈춘다."""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    if min(px[0, 0][3], px[w - 1, 0][3], px[0, h - 1][3]) < 10:
        return im
    mask = Image.new("L", im.size, 255)
    mp = mask.load()
    todo = deque([(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)])
    while todo:
        x, y = todo.popleft()
        if not (0 <= x < w and 0 <= y < h) or mp[x, y] == 0:
            continue
        r, g, b, a = px[x, y]
        if a > 10 and max(r, g, b) > 62:
            continue
        mp[x, y] = 0
        todo.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])
    mask = mask.filter(ImageFilter.GaussianBlur(.6))
    im.putalpha(ImageChops.multiply(im.getchannel("A"), mask))
    return im


def faces(repos, cards):
    out = ROOT / "src/img/face"
    out.mkdir(parents=True, exist_ok=True)
    for name, (src, box, *hang) in FACES.items():
        path = repos / src[2:] if src[0] == "R" else cards / src[2:]
        im = Image.open(path).convert("RGBA")
        if hang:  # 배지가 카드의 흰 바탕까지 내려온 그림: 줄 위쪽과 배지만 남긴다
            line, badge = hang[0]
            keep = Image.new("L", (im.width * 2, im.height * 2), 0)
            d = ImageDraw.Draw(keep)
            d.rectangle((0, 0, im.width * 2, line * 2), fill=255)
            d.rounded_rectangle([v * 2 for v in badge], radius=(badge[2] - badge[0]) * 2 // 4, fill=255)
            keep = keep.resize(im.size, Image.LANCZOS)
            back = Image.new("RGBA", im.size, NAVY + (255,))
            back.alpha_composite(im)
            im = Image.composite(back, Image.new("RGBA", im.size, NAVY + (255,)), keep)
        if box:
            im = im.crop(box)
        im = clear(im)
        im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox())
        im.thumbnail((264, 220), Image.LANCZOS)
        im.save(out / f"{name}.webp", quality=88, method=6)
    # 두 코어 냥이는 그림이 크다: 카드의 머리 부분을 그대로 쓰고 가장자리만 흐린다
    for name, src, box in (("neo", cards / "neo.png", (40, 14, 412, 324)), ("archon", cards / "archon.webp", (24, 10, 330, 246))):
        im = Image.open(src).convert("RGBA").crop(box)
        im.thumbnail((420, 300), Image.LANCZOS)
        fade = Image.new("L", im.size, 0)
        m = 16
        ImageDraw.Draw(fade).rounded_rectangle((m, m, im.width - m, im.height - m), 30, fill=255)
        im.putalpha(fade.filter(ImageFilter.GaussianBlur(9)))
        im.save(out / f"{name}.webp", quality=88, method=6)


def table(name):
    """사무실의 자리표(js)를 읽는다."""
    text = (ROOT / "src/office" / name).read_text("utf-8")
    return json.loads(text[text.index("= ") + 2 :].strip().rstrip(";"))


def office():
    base = Image.open(ROOT / "src/office/base-2336.webp").convert("RGB")
    cast = {"prompt": "prompt", "dock": "dock", "cube": "cube", "scout": "scout", "aegis": "aegis", "loupe": "loupe", "rescue": "scarf", "sentinel": "white",
            "vault": "gold", "snap": "camera", "atlas": "phone", "access": "wave", "maestro": "towerL", "trace": "rug", "archon": "archon", "neo": "neo"}
    boxes, out = table("parts.js")["box"], ROOT / "src/img/seat"
    out.mkdir(parents=True, exist_ok=True)
    for cat, part in cast.items():  # 제품 페이지의 머리 그림: 냥이와 그 둘레
        x, y, w, h = boxes[part][:4]
        cx, cy, half = x + w / 2, y + h / 2, 178
        left, top = min(max(cx - half * 4 / 3, 0), base.width - half * 8 / 3), min(max(cy - half, 160), base.height - half * 2)
        base.crop((round(left), round(top), round(left + half * 8 / 3), round(top + half * 2))).save(out / f"{cat}.webp", quality=80, method=6)
    # 발바닥 표시: 사무실 앞 표지판에서 막대를 뺀 부분. 바깥에서 갈색 테두리까지를 비운다
    im = base.crop((1545, 1600, 1697, 1733)).convert("RGBA")
    px, mask, todo = im.load(), Image.new("L", im.size, 255), deque([(x, y) for x in range(im.width) for y in (0, im.height - 1)] + [(x, y) for y in range(im.height) for x in (0, im.width - 1)])
    mp = mask.load()
    while todo:
        x, y = todo.popleft()
        if not (0 <= x < im.width and 0 <= y < im.height) or mp[x, y] == 0 or max(px[x, y][:3]) < 150:
            continue
        mp[x, y] = 0
        todo.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])
    im.putalpha(mask.filter(ImageFilter.GaussianBlur(.7)))
    im = im.crop(mask.getbbox())
    side = max(im.size) + 4
    paw = Image.new("RGBA", (side, side))
    paw.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    paw.resize((96, 96), Image.LANCZOS).quantize(96, method=Image.Quantize.FASTOCTREE).save(ROOT / "src/img/paw.png", optimize=True)
    # 공유 그림(카카오톡, 메신저): 제목이 적힌 위쪽을 뺀 사무실
    base.crop((80, 330, 2256, 330 + round(2176 * 630 / 1200))).resize((1200, 630), Image.LANCZOS).save(ROOT / "src/img/share.jpg", quality=84, optimize=True)


def shots(repos):
    """화면 그림: 제품 저장소의 README에 이미 공개된 것만. 목록은 content/cats.json의 shots."""
    out = ROOT / "src/img/shot"
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads((ROOT / "content/cats.json").read_text("utf-8"))
    for cat in data["cats"] + data["others"]:
        for i, s in enumerate(cat.get("shots", []), 1):
            im = Image.open(repos / cat["repo"] / s["src"]).convert("RGB")
            if "crop" in s:
                im = im.crop(s["crop"])
            wide = s.get("wide", 1280)
            if im.width > wide:
                im = im.resize((wide, round(im.height * wide / im.width)), Image.LANCZOS)
            im.save(out / f"{cat['code'].lower()}-{i}.webp", quality=80, method=6)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=["faces", "shots", "office"])
    p.add_argument("--repos", type=Path)
    p.add_argument("--cards", type=Path)
    a = p.parse_args()
    if a.what == "office":
        office()
    elif a.what == "faces":
        faces(a.repos, a.cards)
    else:
        shots(a.repos)
