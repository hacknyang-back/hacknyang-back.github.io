"""새 냥이 다섯(도트, 파인더, 체인저, 부스트, 아레나)을 사무실에 앉힌다. 그림을 바꿀 때만 돌린다(Pillow, numpy, opencv-python 필요).

    python tools/five.py <재료 폴더>

재료 폴더에 있어야 하는 것
    office.png       열아홉 냥이가 앉은 사무실(3952×1752). tools/office.py에 쓴 것과 같다
    live.webp        v1.7.0의 base-3952.webp. 액세스가 연못가로 옮긴 두 자리만 여기서 가져온다
    furniture.webp   작은 방의 가구 그림(tools/room.py가 쓴다)
    dot, finder, changer, boost, arena(.webp)   흰 바탕에 그린 새 냥이
    arena-front, arena-back, arena-sofa(.webp)  아레나의 걷는 네 장, 뒷모습 네 장, 소파에 앉은 모습(분홍 바탕)

하는 일
    1. 작은 방을 더한 사무실에 다섯을 앉혀 바탕 그림 두 장을 만든다. 이미 있던 냥이와 가구는 한 점도 옮기지 않는다
    2. 다섯의 움직임에 쓸 조각과 아레나의 걷는 그림을 새 장(five.webp)에 모은다. cats.webp, walk.webp, visit.webp는 건드리지 않는다
    3. parts.js와 walk-parts.js에 다섯의 자리표와, 아레나가 지나갈 때 앞을 가리는 것을 더한다
    4. 다섯의 둥근 얼굴과 제품 페이지의 자리 그림, 공유할 때 보이는 그림을 자른다
"""
import json
import re
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from office import BIG, FACE, OFFICE, ROOT, SEAT, enlarge, outline, region, shade
import room

# 냥이마다 발의 가운데와 그림의 폭(사무실의 점), 눈과 꼬리를 두르는 선과 꼬리의 뿌리(원본 그림의 점)
CATS = {
    "dot": dict(foot=(1446, 562), wide=122, hole=(510, 190), eyes=[(370, 348, 96, 100), (560, 348, 96, 100)], shade=.5),
    "boost": dict(foot=(2640, 1290), wide=160, eyes=[(372, 350, 90, 104), (580, 350, 90, 104)], root=(232, 842),
                  tail=[(60, 520), (232, 520), (226, 640), (222, 720), (226, 775), (246, 838), (246, 880), (60, 880)]),
    "finder": dict(foot=(2502, 1526), wide=136, eyes=[(336, 324, 142, 116), (578, 324, 142, 116)], root=(268, 850),
                   tail=[(80, 560), (246, 560), (252, 700), (262, 780), (270, 820), (282, 862), (282, 900), (80, 900)]),
    "changer": dict(foot=(2765, 1528), wide=142, eyes=[(354, 326, 100, 106)]),
    "arena": dict(foot=(2262, 1532), wide=128, eyes=[(338, 290, 118, 132), (576, 290, 118, 132)], root=(686, 830),
                  tail=[(700, 540), (920, 540), (920, 900), (674, 900), (668, 850), (680, 800), (700, 790), (712, 760)]),
}
ROUND = {"dot": (1446, 486, 150), "boost": (2634, 1204, 176), "finder": (2502, 1458, 176), "changer": (2760, 1456, 176), "arena": (2262, 1448, 172)}  # 카드의 둥근 얼굴
WALKS, SITS = 188, 176  # 걷는 그림과 앉은 그림의 키(사무실 1점 = 1.2점)
ACCESS = [(1169, 652, 205, 209), (877, 1251, 199, 209)]  # v1.5.0에서 액세스가 떠난 자리와 새로 간 자리
MORE = 4  # 빈자리 조각은 이만큼 넓게 담는다


def clear(im, pink=False, holes=()):
    """바탕색을 걷어 낸다. 바깥과 이어진 바탕만 지우므로 냥이 안쪽의 흰색은 남는다"""
    a = np.asarray(im.convert("RGB")).astype(np.int32)
    if pink:
        back = np.median(a[:40].reshape(-1, 3), 0)
        far = np.abs(a - back).max(2)
        ground = (far < 34).astype(np.uint8)
    else:
        ground = (a.min(2) > 232).astype(np.uint8)
    _, label = cv2.connectedComponents(ground, connectivity=4)
    out = np.isin(label, np.unique(np.r_[label[0], label[-1], label[:, 0], label[:, -1]])[1 if (label[0] == 0).any() else 0 :]) & (ground > 0)
    for x, y in holes:
        out |= (label == label[y, x]) & (ground > 0)
    solid = (~out).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(solid, connectivity=8)  # 별 모양 표시(만든 도구의 것)와 티를 지운다
    for i in range(1, n):
        x, y, w, h, size = stats[i]
        if size < 60 or pink and size < 4000:
            solid[lab == i] = 0
    edge = cv2.erode(solid, np.ones((3, 3), np.uint8)) if pink else solid
    alpha = cv2.GaussianBlur(edge.astype(np.float32), (0, 0), .8)
    if pink:  # 가장자리에 밴 분홍을 가까운 안쪽 색으로 바꾼다
        deep = cv2.erode(solid, np.ones((7, 7), np.uint8))
        ring = ((solid > 0) & (deep == 0) & ((np.minimum(a[..., 0], a[..., 2]) - a[..., 1]) > 30)).astype(np.uint8)
        paws = a[..., 0] > 200  # 발바닥과 귀의 분홍은 바탕보다 안쪽에 있으므로 남는다
        a = cv2.inpaint(a.astype(np.uint8), (ring & ~(paws & (deep > 0))).astype(np.uint8), 3, cv2.INPAINT_TELEA).astype(np.int32)
    return np.dstack([a, (alpha * 255).clip(0, 255)]).astype(np.uint8)


def shrink(a, w, h):
    """투명도를 곱해서 줄인다. 그래야 가장자리에 바탕색이 묻지 않는다"""
    a = a.astype(np.float32)
    k = a[..., 3:] / 255
    q = cv2.resize(np.dstack([a[..., :3] * k, k]), (w, h), interpolation=cv2.INTER_AREA)
    return np.dstack([(q[..., :3] / np.maximum(q[..., 3:], 1e-4)).clip(0, 255), q[..., 3] * 255]).round().astype(np.uint8)


def over(base, a, x, y):
    h, w = a.shape[:2]
    k = a[..., 3:].astype(np.float32) / 255
    spot = base[y : y + h, x : x + w]
    spot[:] = (spot * (1 - k) + a[..., :3] * k).round()


def shelf(pieces, wide):
    """조각을 키 큰 것부터 줄에 채운다"""
    x = y = tall = 0
    where = {}
    for name in sorted(pieces, key=lambda n: (-pieces[n].height, n)):
        w, h = pieces[name].size
        if x + w > wide:
            x, y, tall = 0, y + tall + 2, 0
        where[name], x, tall = (x, y), x + w + 2, max(tall, h)
    sheet = Image.new("RGBA", (wide, y + tall))
    for name, at in where.items():
        sheet.paste(pieces[name], at)
    return sheet, where


def main(src):
    office = np.asarray(Image.open(src / "office.png").convert("RGB")).copy()
    live = np.asarray(Image.open(src / "live.webp").convert("RGB"))
    for x, y, w, h in ACCESS:
        office[y : y + h, x : x + w] = live[y : y + h, x : x + w]
    office = Image.fromarray(office)
    empty, front = (np.asarray(a).copy() for a in room.place(office, room.draw(office, Image.open(src / "furniture.webp").convert("RGB"))))
    H, W = front.shape[:2]

    # 1. 다섯을 앉힌다
    cut, large, at = {}, {}, {}
    for name, c in CATS.items():
        a = clear(Image.open(src / f"{name}.webp"), holes=[c["hole"]] if "hole" in c else [])
        ys, xs = np.nonzero(a[..., 3] > 40)
        x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
        z = c["wide"] / (x1 - x0)
        w, h = c["wide"], round((y1 - y0) * z)
        cut[name], large[name] = shrink(a[y0:y1, x0:x1], w, h), shrink(a[y0:y1, x0:x1], w * BIG, h * BIG)
        at[name] = (round(c["foot"][0] - w / 2), c["foot"][1] - h)
        c.update(z=z, off=(x0, y0), raw=a[y0:y1, x0:x1])
    bare = front.copy()  # 아레나의 그림자도 없는 사무실
    dark = {n: shade((H, W), [(c["foot"][0], c["foot"][1] - 6, c["wide"] * c.get("shade", .45), c["wide"] * .13)], (.84, .82, .80)) for n, c in CATS.items()}
    for n in CATS:
        front = (front * dark[n]).round().clip(0, 255).astype(np.uint8)
    plain = front.copy()  # 그림자까지 있고 냥이만 없는 사무실
    for n in sorted(CATS, key=lambda n: CATS[n]["foot"][1]):
        over(front, cut[n], *at[n])
    full = Image.fromarray(front)
    full.save(OFFICE / f"base-{W}.webp", quality=84, method=6)
    full.resize((2400, round(2400 * H / W)), Image.LANCZOS).save(OFFICE / "base-2400.webp", quality=84, method=6)

    # 2. 조각
    pieces, box, sprite, path, root = {}, {}, {}, {}, {}
    for name, c in CATS.items():
        (x, y), a = at[name], cut[name]
        h, w = a.shape[:2]
        to = lambda p: ((p[0] - c["off"][0]) * c["z"], (p[1] - c["off"][1]) * c["z"])
        solid = a[..., 3]
        tail = region([to(p) for p in c["tail"]], w, h) if "tail" in c else np.zeros((h, w), np.uint8)
        rest = np.minimum(solid, 255 - tail)
        path[name] = {"body": outline(rest, x, y)}
        box[name] = [x, y, w, h]
        pieces[name] = Image.fromarray(plain[y : y + h, x : x + w]).convert("RGBA")
        for kind, alpha in (("body", rest), ("tail", np.minimum(solid, tail))):
            if not alpha.any():
                continue
            im = Image.fromarray(np.dstack([a[..., :3], alpha]))
            bx = im.getbbox()
            sprite[f"{name}.{kind}"] = [x + bx[0], y + bx[1], bx[2] - bx[0], bx[3] - bx[1]]
            pieces[f"{name}.{kind}"] = im.crop(bx)
        if "tail" in c:
            path[name]["tail"] = outline(np.minimum(solid, tail), x, y)
            root[name] = [round(float(v), 1) for v in (x + to(c["root"])[0], y + to(c["root"])[1])]
        for i, (ex, ey, ew, eh) in enumerate(c["eyes"]):  # 눈을 감았을 때: 눈이 있던 자리를 둘레의 색으로 메운다
            (px, py), z = to((ex, ey)), c["z"]
            px, py, pw, ph = round(px), round(py), max(1, round(ew * z)), max(1, round(eh * z))
            b = large[name]
            m = np.zeros(b.shape[:2], np.uint8)
            m[(py + 1) * BIG : (py + ph - 1) * BIG, (px + 1) * BIG : (px + pw - 1) * BIG] = 255
            fill = cv2.inpaint(b[..., :3].copy(), m, 5, cv2.INPAINT_TELEA)[py * BIG : (py + ph) * BIG, px * BIG : (px + pw) * BIG]
            box[f"{name}.eye{i}"] = [x + px, y + py, pw, ph]
            pieces[f"{name}.eye{i}"] = Image.fromarray(cv2.resize(fill, (pw, ph), interpolation=cv2.INTER_AREA)).convert("RGBA")

    frames = {}
    for side in ("front", "back"):
        a = clear(Image.open(src / f"arena-{side}.webp"), pink=True)
        _, lab, stats, _ = cv2.connectedComponentsWithStats((a[..., 3] > 40).astype(np.uint8), connectivity=8)
        four = sorted(sorted(range(1, len(stats)), key=lambda i: -stats[i][4])[:4], key=lambda i: stats[i][0])
        z = WALKS / max(stats[i][3] for i in four)
        foot = max(stats[i][1] + stats[i][3] for i in four)
        for n, i in enumerate(four):
            x, y, w, h = stats[i][:4]
            one = a[y:foot, x : x + w].copy()
            one[..., 3][lab[y:foot, x : x + w] != i] = 0
            frames[f"{side}.{n}"] = Image.fromarray(shrink(one, round(w * z), round((foot - y) * z)))
    a = clear(Image.open(src / "arena-sofa.webp"), pink=True)
    ys, xs = np.nonzero(a[..., 3] > 40)
    a = a[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]
    frames["sit.0"] = Image.fromarray(shrink(a, round(a.shape[1] * SITS / a.shape[0]), SITS))
    pieces |= {f"walk.{k}": v for k, v in frames.items()}
    (ax, ay), (ah, aw) = at["arena"], cut["arena"].shape[:2]
    seat = [ax - 10, ay - 4, aw + 20, ah + 22]
    x, y, w, h = seat
    pieces["seat"] = Image.fromarray(bare[y - MORE : y + h + MORE, x - MORE : x + w + MORE]).convert("RGBA")
    sheet, where = shelf(pieces, 1024)
    sheet.save(OFFICE / "five.webp", quality=90, alpha_quality=100, method=6)
    for t in (box, sprite):
        for name in t:
            t[name] = [*t[name], *where[name], 2]

    # 3. 자리표
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    f = OFFICE / "parts.js"
    text = f.read_text("utf-8")
    i = text.index("export const PARTS = ") + len("export const PARTS = ")
    parts = json.loads(text[i:].strip().rstrip(";"))
    parts["size"], parts["view"] = [W, H], [0, 90, 3400, H - 90]
    for key, new in (("box", box), ("sprite", sprite), ("path", path), ("root", root)):
        parts[key] = {k: v for k, v in parts[key].items() if k.split(".")[0] not in CATS} | new
    f.write_text(text[:i] + dump(parts) + ";\n", "utf-8", newline="\n")

    def frame(name):
        a = np.asarray(frames[name])[..., 3]
        head = np.nonzero((a[: int(a.shape[0] * .5)] > 128).sum(0) > 8)[0]
        return [*where[f"walk.{name}"], *frames[name].size, round(float(head.min() + head.max() + 1) / 2, 1)]

    f = OFFICE / "walk-parts.js"
    text = f.read_text("utf-8")
    line = lambda key: re.search(rf'^  "{key}": (.+?),?$', text, re.M)
    cats, seats = json.loads(line("cats")[1]), json.loads(line("seat")[1])
    cats["arena"] = {"on": 2, "front": [frame(f"front.{n}") for n in range(4)], "back": [frame(f"back.{n}") for n in range(4)], "sit": [frame("sit.0")]}
    seats["arena"] = [*seat, where["seat"][0] + MORE, where["seat"][1] + MORE, 2]
    text = text.replace(line("cats")[1], dump(cats)).replace(line("seat")[1], dump(seats))
    f.write_text(text, "utf-8", newline="\n")

    # 4. 얼굴과 자리
    def scene(x0, y0, x1, y1):
        pad = 12
        X0, Y0, X1, Y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
        im = enlarge(plain[Y0:Y1, X0:X1])
        for name in sorted(CATS, key=lambda n: CATS[n]["foot"][1]):
            (cx, cy), b = at[name], large[name].astype(np.float32)
            ox, oy, (h, w) = (cx - X0) * BIG, (cy - Y0) * BIG, b.shape[:2]
            sx, sy, ex, ey = max(0, -ox), max(0, -oy), min(w, im.shape[1] - ox), min(h, im.shape[0] - oy)
            if sx >= ex or sy >= ey:
                continue
            k = b[sy:ey, sx:ex, 3:] / 255
            spot = im[oy + sy : oy + ey, ox + sx : ox + ex]
            spot[:] = spot * (1 - k) + b[sy:ey, sx:ex, :3] * k
        q = pad * BIG
        return Image.fromarray(im[q:-q, q:-q].clip(0, 255).round().astype(np.uint8))

    for name, (cx, cy, d) in ROUND.items():
        r = d // 2
        scene(cx - r, cy - r, cx + r, cy + r).resize((300, 300), Image.LANCZOS).save(FACE / f"{name}.webp", quality=86, method=6)
        w, h = 330, 244
        x0, y0 = cx - w // 2, cy - h // 2 + 4
        scene(x0, y0, x0 + w, y0 + h).resize((840, round(840 * h / w)), Image.LANCZOS).save(SEAT / f"{name}.webp", quality=82, method=6)
    full.crop((560, 165, 3560, 1740)).resize((1200, 630), Image.LANCZOS).save(ROOT / "src/img/share.jpg", quality=86, optimize=True, progressive=True)
    full.save(src / "done.png")
    print(f"바탕 {W}×{H}, 새 조각 {len(pieces)}개, 한 장 {sheet.size}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
