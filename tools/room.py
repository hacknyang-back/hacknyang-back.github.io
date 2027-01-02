"""v1.8.0에서 사무실 앞쪽의 오목한 잔디에 지은 방을 그린다. tools/five.py가 부른다(Pillow, numpy, opencv-python 필요).

왜 자로 잰 도형으로 그리는가: 냥이와 달리 벽과 바닥은 선과 단색이라, 그림을 새로 뽑으면 선의 굵기와 색이 조금씩 달라진다.
앞 그림에서 색, 선의 굵기, 바닥 무늬의 간격을 재고, 그 값으로 이어 그리면 어디까지가 옛 그림인지 보이지 않는다.

- 네 배로 크게 그린 뒤 줄여서 선의 가장자리를 부드럽게 한다
- 단색에는 앞 그림과 같은 만큼의 잔결을 더한다
- 그림의 아래를 128점 늘려, 새 앞벽 앞에도 길과 잔디가 있게 한다
"""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

S = 4  # 이만큼 크게 그린다
INK, PAPER = (62, 37, 26), (254, 244, 222)
X0, Y0, X1, GROW = 1560, 1140, 3300, 128  # 새로 그리는 곳의 왼쪽 위와 오른쪽 끝, 아래로 늘리는 만큼
A, B, C = (1945, 1676.7), (2973, 1629), (2502, 1372)  # 왼쪽 앞벽과 오른쪽 앞벽의 발치, 작은 방의 안쪽 모서리
FOOT, HIGH, CAP, BAND = 1715, 145.5, 17, 23.3  # 새 앞벽의 발치, 벽의 높이, 벽 위 두께, 발치의 띠
SLOPE, EAST = .5486, .5533  # 왼쪽 벽과 오른쪽 벽의 기울기. 옛 그림의 선에서 쟀다
P1, P2 = (round(A[0] + (FOOT - A[1]) / SLOPE, 1), FOOT), (round(B[0] - (FOOT - B[1]) / EAST, 1), FOOT)
inner = lambda x: A[1] + (x - A[0]) * SLOPE  # 왼쪽 앞벽의 발치를 이은 선
outer = lambda x: B[1] - (x - B[0]) * EAST  # 오른쪽 앞벽의 발치를 이은 선
left = lambda x: C[1] + (C[0] - x) * SLOPE  # 작은 방의 두 벽이 선 바닥선
right = lambda x: C[1] + (x - C[0]) * SLOPE


class Sheet:
    """그림의 좌표로 그리는 큰 종이"""

    def __init__(self, w, h):
        self.im = Image.new("RGBA", (w * S, h * S), 0)
        self.d = ImageDraw.Draw(self.im)

    def at(self, pts):
        return [((x - X0) * S, (y - Y0) * S) for x, y in pts]

    def fill(self, pts, color):
        self.d.polygon(self.at(pts), fill=color + (255,) if len(color) == 3 else color)

    def line(self, pts, color=INK, w=4.0, close=False):
        q = self.at(pts + pts[:1] if close else pts)
        self.d.line(q, fill=color, width=round(w * S), joint="curve")
        r = w * S / 2
        for x, y in q:
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=color)

    def box(self, pts, color, w=4.0):
        self.fill(pts, color)
        self.line(pts, w=w, close=True)

    def paste(self, im, x, y):
        """그림 좌표 (x, y)에 RGBA 그림을 얹는다"""
        self.im.alpha_composite(im, (round((x - X0) * S), round((y - Y0) * S)))

    def glow(self, pts, color, blur):
        """가장자리가 번지는 그림자"""
        m = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(m).polygon(self.at(pts), fill=color[3])
        top = Image.new("RGBA", self.im.size, color[:3] + (0,))
        top.putalpha(m.filter(ImageFilter.GaussianBlur(blur * S)))
        self.im.alpha_composite(top)


def tiles(sheet, area, light, dark, center, half):
    """바둑판 바닥. center: 진한 칸 하나의 가운데, half: 칸의 반폭과 반높이"""
    top = Image.new("RGBA", sheet.im.size, light + (255,))
    d = ImageDraw.Draw(top)
    (cx, cy), (hx, hy) = center, half
    for i in range(-30, 31):
        for j in range(-30, 31):
            if (i - j) % 2:
                continue
            x, y = cx + i * hx, cy + j * hy
            if i % 2 == 0:
                d.polygon(sheet.at([(x - hx, y), (x, y - hy), (x + hx, y), (x, y + hy)]), fill=dark + (255,))
    m = Image.new("L", sheet.im.size, 0)
    ImageDraw.Draw(m).polygon(sheet.at(area), fill=255)
    sheet.im.paste(top, (0, 0), m)


def up(p, h):
    return (p[0], p[1] - h)


def window(w=92, h=56):
    """앞을 보는 창. 옆벽의 창과 색과 굵기가 같다"""
    im = Image.new("RGBA", ((w + 8) * S, (h + 8) * S), 0)
    d = ImageDraw.Draw(im)
    r = lambda x0, y0, x1, y1, rad, **k: d.rounded_rectangle([(x0 + 4) * S, (y0 + 4) * S, (x1 + 4) * S, (y1 + 4) * S], rad * S, **k)
    r(-2, -2, w + 2, h + 2, 6, fill=INK)
    r(2, 2, w - 2, h - 2, 3, fill=(247, 236, 226))
    for x in (8, w / 2 + 3):
        x1 = x + w / 2 - 11
        r(x - 1, 7, x1 + 1, h - 7, 2, fill=INK)
        pane = Image.new("RGBA", im.size, 0)
        q = ImageDraw.Draw(pane)
        q.rectangle([(x + 6) * S - 2 * S, 14 * S - 1 * S, (x1 + 1) * S, (h - 6) * S], fill=(148, 208, 233, 255))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).rectangle([(x + 6 - 1.2) * S, 13.4 * S, (x1 + 2.2) * S, (h - 5.4) * S], fill=255)
        q.polygon([((x + a) * S, b * S) for a, b in ((4, h - 12), (4, h - 24), (30, 12), (42, 12))], fill=(198, 231, 243, 255))
        im.paste(pane, (0, 0), m)
    return im


def sign(office):
    """비스듬한 벽에 걸렸던 '고양이 사무실' 간판을 앞을 보게 편다. 세로로만 밀어 펴므로 글자의 모양은 그대로다"""
    w, h = 270, 130
    m = np.float32([[1 / S, 0, 2222], [-.5485 / S, 1 / S, 1372]])
    a = cv2.warpAffine(np.asarray(office), m, (w * S, h * S), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
    plate = Image.new("L", (w * S * 2, h * S * 2), 0)
    ImageDraw.Draw(plate).polygon([(x * S * 2, y * S * 2) for x, y in [(9.5, 29), (11, 25), (14.5, 23), (241, 23), (246, 24.5), (252, 30), (253.5, 34), (253.5, 113.5), (251, 116), (21, 117), (16, 114), (11, 107), (9.5, 102)]], fill=255)
    im = Image.fromarray(a)
    im.putalpha(plate.resize(im.size, Image.BOX))
    return im


def bush(office):
    """오른쪽 길가의 작은 덤불 하나를 테두리대로 오린다"""
    x0, y0, x1, y1 = 3194, 1484, 3310, 1562
    a = np.asarray(office)[y0:y1, x0:x1].astype(np.int32)
    green = (a[..., 1] - a[..., 0] > 6).astype(np.uint8)
    _, label, stats, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(green, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), connectivity=4)
    one = (label == 1 + int(np.argmax(stats[1:, 4]))).astype(np.uint8)
    found, _ = cv2.findContours(one, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = np.zeros((a.shape[0] * S, a.shape[1] * S), np.uint8)
    cv2.fillPoly(m, [(max(found, key=cv2.contourArea)[:, 0] * S + S // 2).astype(np.int32)], 255)
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)), (0, 0), 2)
    return Image.fromarray(np.dstack([cv2.resize(a.astype(np.float32), None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC).clip(0, 255), m]).astype(np.uint8), "RGBA")


def cutout(path, pts, w, offset=(500, 60), zoom=4):
    """가구를 테두리대로 오려 폭 w(그림의 점)로 맞춘다"""
    im = Image.open(path).convert("RGB")
    q = [(offset[0] + x / zoom, offset[1] + y / zoom) for x, y in pts]
    m = Image.new("L", (im.width * 8, im.height * 8), 0)
    ImageDraw.Draw(m).polygon([(x * 8, y * 8) for x, y in q], fill=255)
    a = np.asarray(im).astype(np.int32)
    pink = cv2.dilate((np.minimum(a[..., 0], a[..., 2]) - a[..., 1] > 38).astype(np.uint8), np.ones((2, 2), np.uint8))  # 오릴 때 쓴 분홍 바탕
    im.putalpha(Image.fromarray(np.where(pink > 0, 0, np.asarray(m.resize(im.size, Image.BOX))).astype(np.uint8)))
    im = im.crop((int(min(x for x, _ in q)), int(min(y for _, y in q)), int(max(x for x, _ in q)) + 2, int(max(y for _, y in q)) + 2))
    a = np.asarray(im).astype(np.float32)
    k = w / im.width * S
    size = (round(im.width * k), round(im.height * k))
    al = cv2.resize(a[..., 3] / 255, size, interpolation=cv2.INTER_CUBIC).clip(0, 1)
    rgb = cv2.resize(a[..., :3] * a[..., 3:] / 255, size, interpolation=cv2.INTER_CUBIC) / np.maximum(al, .02)[..., None]
    return Image.fromarray(np.dstack([rgb.clip(0, 255), al * 255]).round().astype(np.uint8), "RGBA")


SHELF = [(87, 352), (99, 339), (160, 342), (168, 336), (168, 290), (255, 249), (300, 272), (345, 250), (345, 178), (350, 152), (382, 138), (396, 122), (410, 120), (432, 116), (438, 106), (465, 95), (491, 92), (498, 82), (579, 121), (580, 173), (640, 201), (650, 216), (650, 560), (636, 572), (618, 561), (247, 736), (247, 762), (225, 773), (204, 765), (190, 741), (125, 711), (112, 716), (87, 701)]
BOARD = [(863, 170), (898, 154), (1335, 375), (1335, 734), (1358, 728), (1386, 745), (1386, 765), (1268, 831), (1230, 813), (1230, 790), (1283, 764), (900, 566), (922, 574), (845, 621), (811, 606), (811, 580), (863, 560)]


def outside(s, size, plant):
    """벽 밖: 잔디, 길, 벽 밑의 풀과 그림자"""
    bottom = size[1] + Y0
    lawn, path, grass, dim = (207, 221, 135), (249, 229, 179), (180, 195, 124), (217, 192, 150)
    s.fill([(X0, Y0), (X1, Y0), (X1, bottom), (X0, bottom)], lawn)
    edge = [(1100, 1390), (1700, 1720), (1760, 1752.5), (1858, 1806), (1905, 1830), (1960, 1843), (2200, 1849), (2560, 1847), (2840, 1843), (2892, 1836), (2940, 1818), (3066, 1747), (3716, 1372)]
    s.fill(edge + [(3300, 1300), (B[0], B[1] - 20), (P2[0], FOOT - 60), (P1[0], FOOT - 60), (1100, inner(1100))], path)
    s.glow([(1560, inner(1560)), (1560, inner(1560) + 28), (1900, inner(1900) + 29), (P1[0] - 8, FOOT + 27), (P1[0] + 50, FOOT + 24), (2230, FOOT + 15), (2330, FOOT + 2), P1], (*grass, 255), .7)
    s.glow([P2, (P2[0] - 70, FOOT - 3), (P2[0] + 6, FOOT + 34), (P2[0] + 52, FOOT + 41), (2900, outer(2900) + 72), (3080, outer(3080) + 80), (3300, outer(3300) + 82), (3300, outer(3300)), B], (*dim, 255), .7)
    for x, y, w, tilt in ((2060, 1790, 44, .3), (2250, 1772, 34, .05), (2395, 1806, 46, 0), (2600, 1778, 40, 0), (2755, 1799, 46, -.25), (2170, 1822, 26, .08)):
        s.line([(x - w / 2, y - w / 2 * tilt), (x + w / 2, y + w / 2 * tilt)], (236, 211, 160), 9)
    for x, y in ((2485, 1790), (2504, 1783), (2501, 1799)):
        q = s.at([(x - 8, y - 5), (x + 8, y + 5)])
        s.d.ellipse([*q[0], *q[1]], fill=(236, 211, 160))
    for x, y in ((1846, 1734), (2990, 1717)):  # 옛 그림에도 이 두 자리에 덤불이 있었다
        s.glow([(x - 46, y - 4), (x, y + 8), (x + 54, y - 2), (x + 40, y - 18), (x - 40, y - 18)], (160, 130, 85, 90), 2)
        s.paste(plant, x - plant.width / S / 2, y - plant.height / S + 6)


def tuft(s, x, y, z=1.0, flip=1):
    """벽 밑에 난 풀 한 포기"""
    for dx, dy, lean in ((-9, -17, -5), (0, -24, 1), (9, -19, 6)):
        q = [(x + flip * (dx * .42 - 3.4) * z, y), (x + flip * (dx + lean * .4 - 1) * z, y + dy * .55 * z), (x + flip * (dx + lean) * z, y + dy * z), (x + flip * (dx + 3.2) * z, y + dy * .5 * z), (x + flip * (dx * .42 + 3.4) * z, y)]
        s.fill(q, (157, 187, 98))
        s.line(q[:3], (122, 155, 76), 1.4)
        s.line(q[2:], (122, 155, 76), 1.4)


def wall(s, p, q, face, base, shine, heights=((HIGH, BAND), (HIGH, BAND))):
    """앞벽 한 면: 벽, 발치의 띠와 띠 위의 밝은 선"""
    (hp, bp), (hq, bq) = heights
    s.fill([up(p, hp), up(q, hq), q, p], face)
    s.fill([up(p, bp), up(q, bq), q, p], base)
    s.line([up(p, bp - 3.5), up(q, bq - 3.5)], shine, 2.4)
    s.line([up(p, bp), up(q, bq)], w=4)
    s.line([p, q], w=4.8)


def partition(s, f, x0, x1, side, face, end, high=70):
    """낮은 칸막이의 옆면과 끝. f: 바닥선, side: 두께가 뒤로 가는 쪽"""
    g = lambda x, d: (x, f(x) - d)
    back = lambda p: (p[0] + 15 * side, p[1] - 8.6)
    s.box([g(x0, high), g(x1, high), g(x1, 0), g(x0, 0)], face)
    s.box([g(x1, high), g(x1, 0), back(g(x1, 0)), back(g(x1, high))], end)
    return [g(x0, high), g(x1, high), back(g(x1, high)), back(g(x0, high))]  # 윗면


def draw(office, furniture):
    """office: 냥이가 앉은 옛 사무실. (새 방을 그린 그림, 그 가운데 벽 앞에 다시 덮을 것)을 돌려준다"""
    H = office.height + GROW
    s = Sheet(X1 - X0, H - Y0)
    outside(s, (X1 - X0, H - Y0), bush(office))
    top = FOOT - HIGH - CAP

    # 바닥: 보라, 청록, 작은 방. 칸의 크기와 자리는 옛 바닥에서 쟀다
    seam = (2441, 1317)
    tiles(s, [(1900, 1380), (1900, 1560), (P1[0], top + 9), (2300, top + 9), C, (C[0], C[1] - 80), seam, (2410, 1300), (2200, 1185)], (228, 210, 234), (215, 190, 221), (1801.5, 1316), (71, 39.5))
    tiles(s, [(2417, 1304), (2511, 1252), (2700, 1149), (3060, 1400), (3060, 1560), (P2[0], top + 9), (2600, top + 9), C, (C[0], C[1] - 80), seam], (196, 229, 223), (181, 218, 212), (2818.5, 1138.5), (78.5, 43))
    tiles(s, [C, (C[0] - (top + 9 - C[1]) / SLOPE, top + 9), (C[0] + (top + 9 - C[1]) / SLOPE, top + 9)], (254, 232, 203), (250, 220, 184), (C[0], C[1] + 40), (73, 40))
    wood = [(2380, 1215), (2423, 1240), (2423, 1296), (2417, 1304), (2495, 1261), (2495, 1180)]
    s.fill(wood, (246, 206, 143))

    # 옛 벽에 가려 있던 것: 두 칸막이의 끝, 화분 셋의 밑동
    s.glow([(2511, 1254), (2550, 1233), (2575, 1232), (2530, 1258)], (90, 120, 125, 60), 2)
    s.fill([(2500, 1180), (2511, 1186), (2511, 1252.5), (2497, 1244.5)], (139, 197, 190))
    s.fill([(2511, 1186), (2560, 1160), (2560, 1226), (2511, 1252.5)], (126, 183, 175))
    s.line([(2495, 1180), (2495, 1243.7), (2511, 1252.5), (2560, 1225.6)])
    s.line([(2511, 1186), (2511, 1252.5)])
    s.fill([(2350, 1230), (2410, 1236), (2410, 1300), (2350, 1268)], (253, 229, 173))
    s.fill([(2410, 1236), (2423, 1229), (2423, 1293), (2410, 1300)], (223, 188, 135))
    s.line([(2355, 1270), (2410, 1300), (2423, 1293), (2423, 1229)])
    s.line([(2410, 1236), (2410, 1300)])
    for x, y, flip, dark, body, ring in ((1946, 1513, 1, (216, 116, 90), (233, 138, 110), (62, 22, 20)), (2973, 1465.5, -1, (216, 116, 90), (233, 138, 110), (62, 22, 20)), (2334, 1303, 1, (232, 168, 66), (248, 203, 92), (78, 48, 14))):
        q = [(-25, -36), (-21.5, -14), (-17, -5.5), (-9, -1.2), (0, 0), (9, -1.2), (17, -5.5), (21.5, -14), (25, -36)]
        s.glow([(x - 34, y - 6), (x, y + 9), (x + 30, y - 4), (x, y - 16)], (110, 80, 120, 46), 3)
        s.fill([(x + a, y + b) for a, b in q], body)
        s.fill([(x + a, y + b) for a, b in [(8, -36), (11, -2), *q[6:]]], dark)
        s.line([(x + a, y + b) for a, b in q], ring)

    # 작은 방의 칸막이 둘과 가구
    s.glow([(2330, 1470), (2345, left(2345)), C, (2692, right(2692)), (2715, 1480), (C[0], 1392)], (150, 95, 50, 34), 6)
    a = partition(s, left, C[0], 2345, -1, (252, 219, 183), (233, 191, 151))
    b = partition(s, right, C[0], 2692, 1, (254, 231, 203), (236, 198, 160))
    s.box([a[0], a[1], a[2], up(C, 70 + 17.2), b[2], b[1]], PAPER)
    s.line([(C[0], C[1] - 69), C])
    for pts, w, x, y in ((SHELF, 118, 2432, 1468), (BOARD, 110, 2592, 1471)):
        im = cutout(furniture, pts, w)
        s.glow([(x - w * .46, y - 12), (x + w * .05, y + 5), (x + w * .52, y - 34), (x, y - 40)], (130, 80, 45, 70), 4)
        s.paste(im, x - w / 2, y - im.height / S)

    back = s.im.copy()
    # 냥이 앞에 오는 것: 왼쪽의 짧은 칸막이와 새 앞벽 셋
    s.box(partition(s, left, 2168, 1990, -1, (252, 219, 183), (233, 191, 151)), PAPER)
    w0, e0 = (1900, inner(1900)), (3030, outer(3030))
    wall(s, w0, P1, (254, 214, 119), (171, 128, 104), (194, 152, 126))
    wall(s, P2, e0, (238, 178, 89), (147, 109, 96), (166, 128, 112), ((HIGH, BAND), (144.6, 22.1)))
    wall(s, P1, P2, (248, 198, 104), (160, 119, 101), (182, 141, 120))
    for p in (P1, P2):
        s.line([p, up(p, HIGH)])
    low = [up(w0, HIGH), up(P1, HIGH), up(P2, HIGH), up(e0, 144.6)]
    high = [up(w0, HIGH + CAP), (P1[0] + 4.5, FOOT - HIGH - CAP), (P2[0] - 4.5, FOOT - HIGH - CAP), up(e0, 161.2)]
    s.fill(low + high[::-1], PAPER)
    s.line(low)
    s.line(high)
    board, middle = sign(office), (P1[0] + P2[0]) / 2
    x, y = middle - 131, FOOT - HIGH - 7
    s.glow([(x + 16, y + 112), (x + 250, y + 112), (x + 254, y + 122), (x + 22, y + 124)], (190, 130, 40, 120), 1.5)
    s.paste(board, x, y)
    for a in (16, 217):  # 간판을 건 끈
        rope = [(x + a, y - 7), (x + a + 7, y - 1), (x + a + 11.5, y + 9), (x + a + 14, y + 22), (x + a + 16, y + 33), (x + a + 17, y + 39)]
        s.line(rope, (104, 62, 30), 9.5)
        s.line(rope, (212, 158, 112), 4.6)
    pane = window()
    for dx in (-314, -209, 209, 314):
        s.paste(pane, middle + dx - pane.width / S / 2, 1626 - pane.height / S / 2)
    for a in ((1988, 1706, .9, 1), (2290, 1722, 1, 1), (2612, 1721, .9, -1), (2880, 1686, 1, 1), (2045, 1842, 1, 1), (2735, 1850, 1.1, -1), (2400, 1864, 1.1, 1)):
        tuft(s, *a)
    front = s.im
    return back, front


def place(office, sheets):
    """옛 그림의 아래를 늘리고, 옛 앞벽과 그 밖을 새로 그린 그림으로 바꾼다. 그림마다 하나씩 돌려준다"""
    a = np.asarray(office).astype(np.float32)
    h, w = a.shape[:2]
    rng = np.random.default_rng(18)
    # 늘린 곳: 맨 아래 줄의 색을 부드럽게 이어 내린다. 아래에서 잘려 있던 큰 덤불은 밑동을 둥글게 마무리한다
    strip = a[h - 10 :].mean(0, keepdims=True)
    grown = np.concatenate([a, np.repeat(strip, GROW, 0)])
    plain = np.zeros(w, bool)
    for x0, x1 in ((395, 1080), (3110, 3952)):
        plain[x0:x1] = True
    lawn = np.float32([[207, 221, 135]])
    for i in range(GROW):
        soft = cv2.GaussianBlur(strip, (0, 0), 1 + i * .25, sigmaY=.01)[0]
        grown[h + i] = np.where(plain[:, None], lawn, soft + (lawn - soft) * min(1, i / 24))
    green = (a[h - GROW :, :, 1] < 196) & plain[None]
    _, label = cv2.connectedComponents(green.astype(np.uint8), connectivity=4)
    keep = np.isin(label, np.unique(label[-1][label[-1] > 0]))
    for x in range(w):  # 꽃처럼 덤불 안에 뚫린 곳을 메운다
        on = np.nonzero(keep[:, x])[0]
        if len(on):
            keep[on[0] :, x] = True
    # 덤불의 밑동: 잘린 모양을 납작하게 뒤집어 잇고, 안은 덤불의 그늘진 풀빛으로 채운다
    deep = (GROW * 9) // 20
    low = cv2.resize(keep[::-1].astype(np.float32), (w, deep), interpolation=cv2.INTER_AREA)
    low = np.concatenate([low, np.zeros((GROW - deep, w), np.float32)])
    leaf = cv2.GaussianBlur(np.where(keep[-1:, :, None], a[h - 6 :].mean(0, keepdims=True), np.float32([[72, 128, 72]])), (0, 0), 14, sigmaY=.01)
    shade = np.linspace(1, .84, deep).tolist() + [.84] * (GROW - deep)
    body = leaf * np.float32(shade)[:, None, None]
    near = np.clip(1 - np.arange(GROW) / 16, 0, 1)[:, None, None].astype(np.float32)  # 잘린 줄의 색에서 시작해 서서히 바뀐다
    body = body * (1 - near) + a[h - 2 :].mean(0, keepdims=True) * near
    solid = (low > .5).astype(np.uint8)
    rim = cv2.GaussianBlur((solid - cv2.erode(solid, np.ones((9, 9), np.uint8), borderValue=1)).astype(np.float32), (0, 0), .8)[..., None]
    rim[:5] = 0
    body = body * (1 - rim) + np.float32([[46, 92, 52]]) * rim
    k = cv2.GaussianBlur(solid.astype(np.float32), (0, 0), .8)[..., None]
    grown[h:] = grown[h:] * (1 - k) + body * k
    grown[h:] += rng.normal(0, 1.1, (GROW, w, 1)) * (1 - k)
    m = Image.new("L", ((X1 - X0) * S, (h + GROW - Y0) * S), 0)
    # 여기부터 새 그림: 왼쪽은 꽃덤불의 바깥, 위는 옛 벽의 윗면이 바닥과 닿던 선
    area = [(1742, h + GROW), (1742, 1690), (1766, 1668), (1775, inner(1775) + 20), (1900, inner(1900) + 20), (1932, inner(1932) + 2.5), (1932, inner(1932) - 164.5), (1945, 1510.5), (2304, 1315), (2500, 1204.5), (2973, 1462.5), (2990, 1454), (2990, outer(2990) + 2.5), (3052, outer(3052) + 2.5), (3052, 1741), (3085, 1752), (3085, h + GROW)]
    ImageDraw.Draw(m).polygon([((x - X0) * S, (y - Y0) * S) for x, y in area], fill=255)
    size = (X1 - X0, h + GROW - Y0)
    m = np.asarray(m.resize(size, Image.BOX)).astype(np.float32) / 255
    soft = cv2.GaussianBlur(m, (0, 0), 4)
    below = np.zeros_like(m)  # 잔디와 길에서는 넓게 섞는다
    yy, xx = np.mgrid[Y0 : Y0 + size[1], X0 : X0 + size[0]]
    below[(yy > inner(xx) + 34) & (xx < 1900) | (yy > outer(xx) + 6) & (xx > 3000)] = 1
    m = np.where(below > 0, np.minimum(m, np.clip(soft * 2 - 1, 0, 1)), m)[..., None]
    out = []
    grain = rng.normal(0, 1.1, (size[1], size[0], 1))
    for one in sheets:
        b = np.asarray(one.convert("RGB").resize(size, Image.BOX)).astype(np.float32) + grain
        c = grown.copy()
        c[Y0:, X0:X1] = c[Y0:, X0:X1] * (1 - m) + b * m
        out.append(c.clip(0, 255).round().astype(np.uint8))
    return out


if __name__ == "__main__":
    import sys
    from pathlib import Path
    src = Path(sys.argv[1])
    room = Image.open(src / "office.png").convert("RGB")
    for name, one in zip(("back", "front"), place(room, draw(room, src / "furniture.webp"))):
        Image.fromarray(one).save(src / f"{name}.png")
