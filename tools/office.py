"""넓힌 사무실 그림을 사이트에 맞게 준비한다. 그림을 바꿀 때만 돌린다(Pillow, numpy, opencv-python 필요).

    python tools/office.py <재료 폴더>

재료 폴더에 있어야 하는 것
    office.png   냥이가 모두 앉은 사무실(3952×1752). 별자리와 책의 빛은 없다
    empty.png    새 냥이 아홉이 없는 사무실. 냥이가 움직일 때 뒤로 보일 바탕이다
    cut/*.png    새 냥이 아홉의 투명 그림. 가구에 가린 곳은 비어 있다
    big/*.png    같은 그림을 원본에서 세 배 크기로 뽑은 것. 카드와 제품 페이지에 또렷하게 쓴다
    walk/*.png   문에 손님이 오는 장면의 걷는 그림. prism-front-1~4, guest-front-1~4, guest-back-1~4, prism-front-hello(투명. tools/steps.py가 오려 준다. 그림 1.2점이 사무실 1점)
                 낮잠 고양이가 산책하는 장면: sleeper-front-1~4, sleeper-back-1~4, sleeper-pose-stretch, crouch, leap, land
                 액세스가 연못가를 걷는 그림: access-front-1~4(tools/stride.py가 만든다)
    tower.png    낮잠 고양이와 zZ 풍선이 없는 빈 캣타워. 놓을 자리는 아래의 TOWER

하는 일
    1. 바탕 그림을 두 크기로 줄인다
    2. v1.0.0의 자리표를 새 그림에 맞게 오른쪽으로 640점 옮기고, 새 냥이의 테두리와 꼬리와 눈을 더한다
    3. 움직임에 쓸 조각을 한 장(cats.webp)에 모은다
    4. 카드의 둥근 얼굴과 제품 페이지의 자리 그림을 자른다. 모두 같은 사무실 그림에서 나온다
    5. 손님과 프리즘과 낮잠 고양이와 액세스의 걷는 그림을 한 장(visit.webp)에 모은다
"""
import io
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OFFICE, FACE, SEAT = ROOT / "src/office", ROOT / "src/img/face", ROOT / "src/img/seat"
FROM, LEFT, BIG = "v1.0.0", 640, 3
VIEW = [0, 90, 3400, 1610]  # 움직임을 그리는 곳: 건물과 그 둘레, 손님이 걸어오는 왼쪽 길. 오른쪽 잔디까지 그리면 느려진다

# 새 냥이: 그림의 왼쪽 위 자리, 눈 둘(그림 안의 x, y, 폭, 높이), 꼬리를 두르는 선과 꼬리의 뿌리
NEW = {
    "neo": dict(at=(2304, 755), eyes=[(76, 88, 13, 15), (114, 84, 13, 15)], root=(161, 170),
                tail=[(152.5, 108), (152.5, 140), (153.5, 152), (155.5, 160), (158.5, 166), (163, 173), (166, 177.5), (208, 177.5), (208, 108)]),
    "sentinel": dict(at=(2213, 951), eyes=[(34, 41, 27, 27), (77, 41, 27, 27)], root=(115, 130),
                     tail=[(115.5, 78.5), (114, 112), (116, 119), (116, 131), (115, 136), (113.5, 140.5), (112, 143), (145, 143), (145, 78.5)]),
    "maestro": dict(at=(1072, 839), eyes=[(44, 43, 17, 19), (84, 43, 17, 19)], root=(28, 131),
                    tail=[(0, 84), (25, 84), (25, 118), (25.8, 126), (27.3, 132), (29.5, 137.5), (29.5, 141), (0, 141)]),
    "trace": dict(at=(2150, 1131), eyes=[(20, 55, 16, 17), (56, 58, 17, 18)]),  # 꼬리를 의자에 말고 있다
    "access": dict(at=(893, 1266), eyes=[(71, 59, 12, 18), (106, 56, 11, 17)], root=(32, 134),
                   tail=[(0, 88), (22, 88), (26, 104), (29, 118), (30.2, 126), (30.5, 134), (30.5, 143), (0, 143)]),
    "atlas": dict(at=(1886, 1091), eyes=[(39, 45, 20, 20), (84, 45, 20, 20)], root=(106, 143),
                  tail=[(108, 121), (107.8, 131), (108, 138), (106.6, 145), (105, 151), (139, 151), (139, 117), (121, 117), (118, 121)]),
    "prism": dict(at=(2739, 1137), eyes=[(65, 57, 17, 16), (100, 52, 17, 18)], root=(29, 131),
                  tail=[(0, 84), (25, 84), (24.5, 110), (26.5, 119), (28, 125), (28.5, 132), (30, 139.5), (30, 141), (0, 141)]),
    "noah": dict(at=(2999, 1104), eyes=[(30, 54, 17, 21), (68, 54, 18, 21)]),  # 꼬리가 몸 뒤에 있다
    "flow": dict(at=(2836, 926), eyes=[(89, 34, 13, 21)], root=(36, 131),  # 뒤로 돌아 있어 눈이 하나만 보인다
                 tail=[(0, 88), (21, 88), (26.5, 100), (28.3, 110), (30, 117), (32, 123), (34, 127), (34, 139), (0, 139)]),
}
GONE = {"neo", "white", "phone", "wave", "rug"}  # 새 그림으로 바뀐 옛 조각

# 카드의 둥근 얼굴과 제품 페이지의 자리: 가운데와 원의 지름. 머리가 모두 비슷한 크기로 보이게 맞췄다
ROUND = {
    "neo": (2406, 868, 214), "archon": (1606, 466, 212), "prompt": (2146, 806, 168), "dock": (2085, 610, 176), "cube": (2294, 725, 168), "maestro": (1138, 912, 178),
    "aegis": (1166, 480, 176), "scout": (1944, 694, 170), "sentinel": (2284, 1030, 184), "prism": (2806, 1220, 184), "loupe": (1798, 768, 176), "trace": (2214, 1214, 184),
    "rescue": (1353, 972, 176), "noah": (3057, 1186, 188), "atlas": (1955, 1176, 190), "access": (975, 1355, 196), "vault": (2502, 1044, 176), "snap": (1506, 1100, 176), "flow": (2912, 1008, 184),
}

# 이 넷은 사무실에서 옆이나 뒤를 본다. 카드에서는 얼굴이 보여야 하므로, 정면을 보던 때(v1.1.0을 만들던 2026-12-25)의 사무실에서 자른 얼굴을 그대로 둔다
KEEP = {"flow", "prism", "access", "trace"}


# 문으로 가는 길에서 냥이를 가리는 것. 좌표는 새 그림의 점이고, 뜻은 walk-parts.js의 front와 같다
FRONT = [
    dict(name="partition", base=[2495, 1243.7, 2511, 1252.5, 2659, 1171.1], path=[2495, 1243.7, 2495, 1173.7, 2643, 1092.3, 2659, 1101.1, 2659, 1171.1, 2511, 1252.5]),
    dict(name="desk_prism", base=[2789, 1330.5, 2861, 1370.1, 2987, 1300.9], path=[2789, 1330.5, 2789, 1271.5, 2915, 1202.3, 2987, 1241.9, 2987, 1300.9, 2861, 1370.1]),
    dict(name="chair", base=[2150, 1300, 2215, 1335, 2283, 1300], path=[2214, 1228, 2215.5, 1170, 2216.5, 1160, 2219, 1156, 2231, 1149, 2236, 1147.5, 2243, 1148.5, 2257, 1156, 2287, 1170, 2293, 1176, 2297, 1185, 2298.5, 1200, 2299, 1262, 2296, 1267, 2285, 1273, 2282, 1276.5, 2284, 1283, 2283.5, 1300, 2215, 1336, 2150, 1306, 2146, 1280, 2150, 1273, 2197, 1244, 2205, 1241.5, 2221, 1242]),
    dict(name="screen", base=[1553, 1341, 1743, 1238], path=[1541.5, 1264.5, 1590, 1238, 1728, 1160.5, 1744.5, 1169.5, 1744.5, 1238.5, 1698, 1262, 1592, 1320, 1553, 1300, 1541.5, 1292]),
    dict(name="pot", base=[1515, 1288, 1590, 1288], path=[1502, 1242, 1506, 1238, 1514, 1236.5, 1522, 1237, 1515, 1224, 1510, 1208, 1510.5, 1205, 1516, 1205, 1527, 1211, 1536, 1221, 1536, 1212, 1540, 1198, 1545, 1188, 1548, 1187, 1551, 1190, 1557, 1203, 1559.5, 1214, 1559, 1223, 1566, 1213, 1580, 1206, 1584.5, 1206, 1584, 1213, 1577, 1229, 1573, 1236, 1583, 1235.5, 1591, 1237, 1544, 1264, 1541.5, 1292, 1525, 1284, 1519, 1271, 1517, 1262, 1520, 1257, 1509, 1250]),
]
# 앞문. 안쪽에 있는 냥이는 벽과 차양에 가린다. hole은 문이 열렸을 때 안이 보이는 곳이다
DOOR = dict(
    wall=[1100, 1049, 1304, 1161.5, 1309.5, 1166, 1310, 1179, 1345, 1199, 1400, 1228.5, 1438, 1249.5, 1452.5, 1242.5, 1480, 1257, 1550, 1296.5, 1592, 1319, 1700, 1378, 1700, 1540, 1480, 1420, 1430, 1393, 1298, 1323, 1100, 1210],
    awning=[1290, 1171, 1310, 1179, 1345, 1199, 1380, 1218.5, 1400, 1228.5, 1438.5, 1249.5, 1440.5, 1251, 1440.5, 1272, 1437, 1276, 1412, 1288.5, 1408, 1293, 1402, 1295.5, 1396, 1294, 1390, 1286, 1388, 1281, 1384, 1284, 1378, 1284, 1372, 1279, 1369.5, 1273, 1364, 1274.5, 1358, 1271, 1353, 1262, 1349, 1264.5, 1343, 1264.5, 1336, 1258, 1333, 1251, 1328, 1254.5, 1321, 1253, 1315, 1243.5, 1309, 1243.5, 1302, 1242, 1296, 1232, 1290, 1233, 1282, 1231, 1276, 1222, 1270, 1223.5, 1263, 1222, 1257, 1211, 1256, 1201, 1258, 1197.5],
    hole=[1311.5, 1200, 1419.5, 1258, 1419.5, 1377.5, 1311.5, 1317],
    base=[1298, 1323, 1430, 1393],
)
TOWER = (912, 408)  # 빈 캣타워 그림의 왼쪽 위
# 담 밖에 있는 고양이를 가리는 나무와 이지스 뒤의 덤불. 아래로 이어진 담까지 자를 네모(x0, y0, x1, y1)
COVER = {"tree": (2190, 340, 2400, 640), "bush": (1030, 312, 1236, 600)}
CHAIR = (2724, 1130, 156, 176)  # 프리즘이 일어난 자리. 바닥에 그려 둔 그림자를 걷어 낸다. 앞발이 책상 위에 있어서 모니터까지 넓게 덮는다
LAWN = (888, 1260, 190, 190)  # 액세스가 일어난 자리. 서버만 남는다
SHADE = [(961, 1431, 52, 15), (1013, 1431, 34, 11)]  # 액세스와 서버의 그림자(가운데와 반지름). 걸을 때는 서버의 것만 다시 그린다


def old(name):
    """공개한 첫 버전의 파일. 그 자리표가 새 자리표의 바탕이다."""
    return subprocess.run(["git", "show", f"{FROM}:src/office/{name}"], cwd=ROOT, capture_output=True, check=True).stdout


def split(name):
    text = old(name).decode("utf-8")
    i = text.index("export const")
    return json.loads(text[text.index("= ") + 2 :].strip().rstrip(";"))


def shift(points):
    return [round(v + LEFT, 1) if i % 2 == 0 else v for i, v in enumerate(points)]


def outline(mask, x, y):
    """알파 255의 테두리를 점으로. 가장 큰 덩어리만 쓴다"""
    big = cv2.resize(mask, None, fx=4, fy=4, interpolation=cv2.INTER_LINEAR)
    found, _ = cv2.findContours((big > 110).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    line = cv2.approxPolyDP(max(found, key=cv2.contourArea), 2, True)[:, 0]
    return [round(float(v), 1) for px, py in line for v in ((px + .5) / 4 + x, (py + .5) / 4 + y)]


def region(points, w, h):
    m = np.zeros((h * 8, w * 8), np.uint8)
    cv2.fillPoly(m, [np.int32(np.array(points) * 8)], 255)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)


def enlarge(a, warp=1.3, sharp=.7):
    """옛 냥이는 큰 원본이 없다. 세 배로 부드럽게 늘린 뒤 색을 선 쪽으로 조금 끌어당겨 만화 선을 또렷하게 한다."""
    b = cv2.GaussianBlur(cv2.resize(a, None, fx=BIG, fy=BIG, interpolation=cv2.INTER_CUBIC).astype(np.float32), (0, 0), 1.15)
    y = cv2.GaussianBlur(cv2.cvtColor(b.clip(0, 255) / 255, cv2.COLOR_RGB2GRAY), (0, 0), 1.5)
    slope = lambda v: (cv2.Sobel(v, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(v, cv2.CV_32F, 0, 1, ksize=3) / 8)
    edge = cv2.GaussianBlur(np.minimum(np.hypot(*slope(y)) * 9, 1), (0, 0), 2)
    ux, uy = (cv2.GaussianBlur(np.clip(v * warp * BIG * 6, -2.2, 2.2), (0, 0), .9) for v in slope(edge))
    h, w = y.shape
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    b = cv2.remap(b, gx - ux, gy - uy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return (b + (b - cv2.GaussianBlur(b, (0, 0), 1.8)) * sharp).clip(0, 255)


def shade(shape, ovals, tone=(.80, .84, .74)):
    """풀밭에 진 그림자. 바탕에 곱할 값"""
    k = 4
    m = np.zeros((shape[0] * k, shape[1] * k), np.uint8)
    for x, y, a, b in ovals:
        cv2.ellipse(m, (round(x * k), round(y * k)), (round(a * k), round(b * k)), 0, 0, 360, 255, -1)
    m = cv2.GaussianBlur(cv2.resize(m, (shape[1], shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), .8)[..., None]
    return 1 - m + m * np.float32(tone)


def server(big):
    """액세스의 큰 그림에서 서버만 떼어 낸다. 꽂혀 있던 전선은 같은 면의 색으로 메운다"""
    a = big[..., :3].astype(np.float32)
    a[472:499, 354:375] = a[452:464, 354:375].mean(0)  # 왼쪽 모서리는 위아래로 똑같다
    for y in range(457, 495):
        for x in range(375, 402):
            if y > 458 + (x - 375) * .24:
                a[y, x] = a[round(y + (404 - x) * .24), 402:407].mean(0)
    edge = [(357, 395), (357, 489), (361, 500), (367, 507), (425, 526), (438, 527), (492, 500), (498, 490), (498, 380), (490, 371), (430, 358), (418, 359), (365, 382), (358, 390)]
    m = region(edge, *a.shape[1::-1]).astype(np.float32) / 255 * (big[..., 3] / 255)
    size = (a.shape[1] // BIG, a.shape[0] // BIG)
    thin = cv2.resize(m, size, interpolation=cv2.INTER_AREA)[..., None]
    return cv2.resize(a * m[..., None], size, interpolation=cv2.INTER_AREA), thin  # 투명도를 곱한 색과 투명도


def main(src):
    room, empty = (np.asarray(Image.open(src / f).convert("RGB")) for f in ("office.png", "empty.png"))
    H, W = room.shape[:2]
    cut = {k: np.asarray(Image.open(src / f"cut/{k}.png").convert("RGBA")) for k in NEW}
    big = {k: np.asarray(Image.open(src / f"big/{k}.png").convert("RGBA")) for k in NEW}

    # 1. 바탕
    full = Image.fromarray(room)
    full.save(OFFICE / f"base-{W}.webp", quality=84, method=6)
    full.resize((2400, round(2400 * H / W)), Image.LANCZOS).save(OFFICE / "base-2400.webp", quality=84, method=6)

    # 2. 자리표
    parts, walk = split("parts.js"), split("walk-parts.js")
    atlas = Image.open(io.BytesIO(old("cats.webp"))).convert("RGBA")
    pieces, box, path, sprite, root = {}, {}, {}, {}, {}
    for name, b in parts["box"].items():
        if name.split(".")[0] in GONE:
            continue
        box[name] = [b[0] + LEFT, *b[1:4]]
        pieces[name] = atlas.crop((b[4], b[5], b[4] + b[2], b[5] + b[3]))
    for name, p in parts["path"].items():
        if name not in GONE:
            path[name] = {k: shift(v) for k, v in p.items()}
    for name, c in NEW.items():
        (x, y), a = c["at"], cut[name]
        h, w = a.shape[:2]
        solid = a[..., 3]
        tail = region(c["tail"], w, h) if "tail" in c else np.zeros((h, w), np.uint8)
        rest = np.minimum(solid, 255 - tail)
        path[name] = {"body": outline(rest, x, y)}
        box[name] = [x, y, w, h]
        pieces[name] = Image.fromarray(empty[y : y + h, x : x + w]).convert("RGBA")
        for kind, alpha in (("body", rest), ("tail", np.minimum(solid, tail))):
            if not alpha.any():
                continue
            im = Image.fromarray(np.dstack([a[..., :3], alpha]))
            bx = im.getbbox()
            sprite[f"{name}.{kind}"] = [x + bx[0], y + bx[1], bx[2] - bx[0], bx[3] - bx[1]]
            pieces[f"{name}.{kind}"] = im.crop(bx)
        if "tail" in c:
            path[name]["tail"] = outline(np.minimum(solid, tail), x, y)
            root[name] = [x + c["root"][0], y + c["root"][1]]
        for i, (ex, ey, ew, eh) in enumerate(c["eyes"]):  # 눈을 감았을 때: 눈이 있던 자리를 둘레의 색으로 메운다
            m = np.zeros((h * BIG, w * BIG), np.uint8)
            m[(ey + 1) * BIG : (ey + eh - 1) * BIG, (ex + 1) * BIG : (ex + ew - 1) * BIG] = 255
            fill = cv2.inpaint(big[name][..., :3], m, 5, cv2.INPAINT_TELEA)[ey * BIG : (ey + eh) * BIG, ex * BIG : (ex + ew) * BIG]
            box[f"{name}.eye{i}"] = [x + ex, y + ey, ew, eh]
            pieces[f"{name}.eye{i}"] = Image.fromarray(cv2.resize(fill, (ew, eh), interpolation=cv2.INTER_AREA)).convert("RGBA")

    # 3. 조각을 한 장에. 키 큰 것부터 줄을 채운다
    x = y = tall = 0
    where = {}
    for name in sorted(pieces, key=lambda n: -pieces[n].height):
        w, h = pieces[name].size
        if x + w > 1400:
            x, y, tall = 0, y + tall + 2, 0
        where[name], x, tall = (x, y), x + w + 2, max(tall, h)
    sheet = Image.new("RGBA", (1400, y + tall))
    for name, at in where.items():
        sheet.paste(pieces[name], at)
    sheet.save(OFFICE / "cats.webp", quality=90, alpha_quality=100, method=6)
    for t in (box, sprite):
        for name in t:
            t[name] = [*t[name], *where[name]]

    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    (OFFICE / "parts.js").write_text(
        "// 그림에서 뽑은 자리표. tools/office.py가 만든다. 손으로 고치지 않는다.\n"
        "// box: 냥이가 움직일 때 뒤로 보일 바탕과 감은 눈 [그림 x, y, 폭, 높이, cats.webp의 x, y]. sprite: 새 냥이의 몸과 꼬리(같은 꼴)\n"
        "// path: 테두리 점. root: 꼬리의 뿌리\n"
        "// size: 바탕 그림의 폭과 높이. view: 움직임을 그리는 네모 [x, y, 폭, 높이]\n"
        f"export const PARTS = {dump(dict(size=[W, H], view=VIEW, box=box, sprite=sprite, path=path, root=root))};\n", "utf-8", newline="\n")

    for group in (walk["node"], walk["home"]):
        for k, v in group.items():
            group[k] = shift(v)
    walk["seat"] = {k: [v[0] + LEFT, *v[1:]] for k, v in walk["seat"].items()}
    walk["front"] = [dict(f, base=shift(f["base"]), path=shift(f["path"])) for f in walk["front"]]
    walk["front"] += FRONT
    walk["door"] = DOOR
    walk["neo"] = {"book": [2408, 963]}

    # 손님이 오는 장면의 그림. 이미 있는 walk.webp는 건드리지 않고 한 장을 따로 만든다
    steps = {p.stem: Image.open(p).convert("RGBA") for p in sorted((src / "walk").glob("*.png"))}
    dark = shade((H, W), [(2788, 1284, 55, 17)], (.86, .84, .80))
    teal = (empty[..., 1] > empty[..., 0]) & (empty.min(2) > 120)  # 바닥만. 책상은 그대로 둔다
    floor = np.where(teal[..., None], empty / dark, empty)
    more = 4  # 빈자리 조각은 이만큼 넓게 담아 둔다. 압축하면 투명한 곳과 닿은 가장자리의 색이 변해서 줄이 보인다
    piece = lambda a, x, y, w, h: Image.fromarray(a[y - more : y + h + more, x - more : x + w + more].clip(0, 255).round().astype(np.uint8)).convert("RGBA")
    steps["seat"] = piece(floor, *CHAIR)
    grass = empty / shade((H, W), SHADE) * shade((H, W), [(1036, 1435, 31, 10)])
    paint, thin = server(big["access"])
    ax, ay = NEW["access"]["at"]
    here = grass[ay : ay + thin.shape[0], ax : ax + thin.shape[1]]
    here[:] = here * (1 - thin) + paint
    steps["lawn"] = piece(grass, *LAWN)
    steps["tower"] = Image.open(src / "tower.png").convert("RGBA")
    x = y = tall = 0
    spot = {}
    for name in sorted(steps, key=lambda n: (-steps[n].height, n)):
        w, h = steps[name].size
        if x + w > 1024:
            x, y, tall = 0, y + tall + 2, 0
        spot[name], x, tall = (x, y), x + w + 2, max(tall, h)
    page = Image.new("RGBA", (1024, y + tall))
    for name, at in spot.items():
        page.paste(steps[name], at)
    page.save(OFFICE / "visit.webp", quality=90, alpha_quality=100, method=6)

    def frame(name):
        a = np.asarray(steps[name])[..., 3]
        head = np.nonzero((a[: int(a.shape[0] * .5)] > 128).sum(0) > 8)[0]  # 꼬리와 수염을 빼고 머리의 가운데
        return [*spot[name], *steps[name].size, round(float(head.min() + head.max() + 1) / 2, 1)]

    for name in sorted(steps):
        if name.count("-") == 2:
            who, side, n = name.split("-")
            walk["cats"].setdefault(who, {"on": 1}).setdefault(side if n.isdigit() else n, []).append(frame(name))
    for who, name, r in (("prism", "seat", CHAIR), ("access", "lawn", LAWN)):
        walk["seat"][who] = [*r, spot[name][0] + more, spot[name][1] + more, 1]
    walk["seat"]["sleeper"] = [*TOWER, *steps["tower"].size, *spot["tower"], 1]
    bare = Image.fromarray(room)  # 캣타워의 두 고양이가 없는 사무실
    bare.paste(steps["tower"], TOWER)
    x, y, w, h, ax, ay = walk["seat"]["aegis"]
    seat = Image.open(OFFICE / "walk.webp").convert("RGBA").crop((ax, ay, ax + w, ay + h))
    bare.paste(seat, (x, y), seat)
    bare = cv2.GaussianBlur(np.asarray(bare), (0, 0), .6).astype(int)
    walk["cover"] = {}
    for name, (x0, y0, x1, y1) in COVER.items():
        a = bare[y0:y1, x0:x1]
        light = ((a[..., 1] >= 196) & (a[..., 2] <= 170)).astype(np.uint8)  # 잔디는 밝은 풀빛이다
        _, label = cv2.connectedComponents(light, connectivity=4)
        walk["cover"][name] = outline(np.where(label == label[2, x1 - x0 >> 1], 0, 255).astype(np.uint8), x0, y0)  # 위쪽 가운데의 잔디와 이어지지 않은 곳
    head = old("walk-parts.js").decode("utf-8").split("export const")[0].replace("2336×1752", f"{W}×{H}").replace("그림에서 뽑았으므로 손으로 고치지 않는다", "tools/office.py가 만든다. 손으로 고치지 않는다")
    head = head.replace("// neo: ", "// door: 앞문의 벽, 차양, 문이 열렸을 때 안이 보이는 곳, 벽의 바닥선. cover: 담 밖의 고양이를 가리는 나무와 덤불. cats와 seat의 on, 끝의 1: walk.webp가 아니라 visit.webp에 있다\n// neo: ")
    head = head.replace("neo: 책의 가운데, 책장의 두 끝, 이마의 별, 얼굴의 가운데. 빛과 지식 구슬이 나오는 곳", "neo: 책의 가운데. 빛과 지식 구슬이 나오는 곳")
    rows = ",\n".join(f'  "{k}": ' + ("[\n    " + ",\n    ".join(dump(f) for f in v) + "\n  ]" if k == "front" else dump(v)) for k, v in walk.items())
    (OFFICE / "walk-parts.js").write_text(head + "export const WALK = {\n" + rows + "\n};\n", "utf-8", newline="\n")

    # 4. 카드의 얼굴과 자리. 세 배로 키운 사무실에 원본에서 뽑은 새 냥이를 같은 자리에 얹는다
    def scene(x0, y0, x1, y1):
        pad = 12
        X0, Y0, X1, Y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
        im = enlarge(room[Y0:Y1, X0:X1])
        for name, c in sorted(NEW.items(), key=lambda kv: kv[1]["at"][1] + cut[kv[0]].shape[0]):
            (cx, cy), a, b = c["at"], cut[name], big[name].astype(np.float32)
            h, w = a.shape[:2]
            if cx >= X1 or cx + w <= X0 or cy >= Y1 or cy + h <= Y0:
                continue
            small = cv2.resize(b[..., 3], (w, h), interpolation=cv2.INTER_AREA)
            hidden = cv2.dilate(((small > 200) & (a[..., 3] < 20)).astype(np.uint8) * 255, np.ones((3, 3), np.uint8))  # 가구에 가린 곳은 사무실 그림 그대로
            seen = 1 - cv2.GaussianBlur(cv2.resize(hidden, None, fx=BIG, fy=BIG, interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255, (0, 0), 1).clip(0, 1)
            alpha = b[..., 3] / 255 * seen
            ox, oy = (cx - X0) * BIG, (cy - Y0) * BIG
            sx, sy, ex, ey = max(0, -ox), max(0, -oy), min(w * BIG, im.shape[1] - ox), min(h * BIG, im.shape[0] - oy)
            k = alpha[sy:ey, sx:ex, None]
            spot = im[oy + sy : oy + ey, ox + sx : ox + ex]
            spot[:] = spot * (1 - k) + b[sy:ey, sx:ex, :3] * k
        q = pad * BIG
        return Image.fromarray(im[q:-q, q:-q].clip(0, 255).round().astype(np.uint8))

    for folder in (FACE, SEAT):
        folder.mkdir(parents=True, exist_ok=True)
    for name, (cx, cy, d) in ROUND.items():
        r = d // 2
        if name not in KEEP:
            scene(cx - r, cy - r, cx + r, cy + r).resize((300, 300), Image.LANCZOS).save(FACE / f"{name}.webp", quality=86, method=6)
        w, h = 330, 244  # 제품 페이지: 냥이와 그 둘레
        x0, y0 = min(max(cx - w // 2, 0), W - w), min(max(cy - h // 2 + 4, 0), H - h)
        scene(x0, y0, x0 + w, y0 + h).resize((840, round(840 * h / w)), Image.LANCZOS).save(SEAT / f"{name}.webp", quality=82, method=6)
    print(f"바탕 2장, 조각 {len(pieces)}개, 얼굴 {len(ROUND) - len(KEEP)}마리, 자리 {len(ROUND)}마리")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
