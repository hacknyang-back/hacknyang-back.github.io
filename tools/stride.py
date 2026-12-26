"""흰 바탕에 한 자세만 있는 걷는 그림(액세스)을 네 장짜리 걸음으로 만든다(Pillow, numpy, opencv-python 필요).

    python tools/stride.py <그림.png> <이름> <재료 폴더>/walk

새로 그리지 않는다. 받은 그림을 고무판처럼 조금씩 늘이고 돌려서 네 장을 얻는다.
1. 얼굴의 갈색 무늬는 가장자리가 또렷한 동그라미라서, 사무실에 앉은 그림처럼 부드럽게 번지게 한다
2. steps.py의 cut으로 흰 바탕을 걷어 낸다
3. 두 다리를 엉덩이를 축으로 번갈아 돌리고, 꼬리와 열쇠를 든 팔과 몸통도 조금씩 흔든다
4. 다른 냥이와 같은 비율로 줄이고, 다른 걷는 그림처럼 오른쪽을 보게 뒤집는다. 왼쪽으로 걸을 때는 화면에서 다시 뒤집는다
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from steps import cut

TALL = 207  # 줄인 뒤의 키. 앉은 그림의 머리와 크기가 맞는다
FACE = (270, 225, 640, 600)  # 얼굴의 갈색 무늬와 그 둘레
# 축(x, y), 움직일 곳의 네모(x0, y0, x1, y1), 네모의 가장자리가 풀리는 폭(왼쪽, 위, 오른쪽, 아래)
PARTS = {
    "near": ((468, 742), (300, 768, 562, 960), (1, 84, 84, 1)),
    "far": ((640, 742), (540, 768, 780, 960), (84, 84, 1, 1)),
    "tail": ((700, 742), (694, 500, 900, 790), (26, 1, 1, 1)),
    "arm": ((398, 622), (120, 500, 402, 760), (1, 1, 60, 1)),
}
# 네 장: 부분마다 (도는 각도, 위로 드는 만큼). 양수면 발이 오른쪽(뒤)으로 간다. body는 몸통 전체의 기울기
STEPS = [
    dict(near=(0, 0), far=(4, 0), tail=(0, 0), arm=(0, 0), body=-1.2),
    dict(near=(-11, -8), far=(-9, 16), tail=(4, 0), arm=(-3, 0), body=0),
    dict(near=(-21, -10), far=(17, 9), tail=(0, 0), arm=(-5, 0), body=1.2),
    dict(near=(-9, 14), far=(11, 0), tail=(-4, 0), arm=(-2, 0), body=0),
]


def soften(rgb, spread=15):
    """크림색 털 위의 갈색 무늬만 번지게 한다. 고글, 코, 입, 볼의 분홍, 외곽선은 그대로 둔다"""
    x0, y0, x1, y1 = FACE
    a = rgb[y0:y1, x0:x1].astype(np.float32)
    fur, mark = (np.median(rgb[y : y + 20, 400:450].reshape(-1, 3), 0).astype(np.float32) for y in (250, 325))  # 이마의 크림색과 그 아래의 갈색
    d = mark - fur
    t = ((a - fur) @ d) / (d @ d)
    skin = ((np.linalg.norm(a - fur - t[..., None] * d, axis=2) < 26) & (t > -.25) & (t < 1.12)).astype(np.uint8)
    core = cv2.erode(((t > .7) & (skin > 0)).astype(np.uint8), np.ones((5, 5), np.uint8))
    n, label, stats, _ = cv2.connectedComponentsWithStats(core)
    core = np.isin(label, [i for i in range(1, n) if stats[i, 4] > 1500]).astype(np.uint8)
    spot = cv2.dilate(core, np.ones((9, 9), np.uint8)) * t.clip(0, 1) * skin  # 무늬만. 볼의 분홍은 들어가지 않는다
    label = cv2.connectedComponents(skin)[1]
    skin = np.isin(label, np.setdiff1d(label[core > 0], [0])).astype(np.float32)  # 무늬가 있는 얼굴의 털. 턱 아래의 몸으로 번지지 않게 한다
    k = lambda v: cv2.GaussianBlur(v.astype(np.float32), (0, 0), spread)
    new = a + (k(spot) / np.maximum(k(skin), 1e-3) - spot)[..., None] * d
    inside = cv2.erode(skin, np.ones((3, 3), np.uint8))[..., None]
    out = rgb.copy()
    out[y0:y1, x0:x1] = (a * (1 - inside) + new * inside).clip(0, 255).round()
    return out


def bend(im, step):
    """부드러운 무게로 부분마다 돌린다. 이어진 곳이 서서히 풀려서 선이 끊어지지 않는다"""
    h, w = im.shape[:2]
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    ease = lambda v: (lambda u: u * u * (3 - 2 * u))(v.clip(0, 1))
    mx, my = gx.copy(), gy.copy()

    def turn(px, py, deg, lift, k):
        nonlocal mx, my
        c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
        x, y = gx - px, gy - py + lift
        mx, my = mx + k * (c * x + s * y - x), my + k * (-s * x + c * y - y + lift)

    for name, ((px, py), (x0, y0, x1, y1), (l, u, r, b)) in PARTS.items():
        k = ease((gx - x0) / l) * ease((gy - y0) / u) * ease((x1 - gx) / r) * ease((y1 - gy) / b)
        turn(px, py, *step[name], k)
    turn(550, 800, step["body"], 0, ease((800 - gy) / 120))
    return cv2.remap(im, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)


def main(sheet, name, out):
    color, alpha = cut(soften(np.asarray(Image.open(sheet).convert("RGB"))))
    _, label, stats, _ = cv2.connectedComponentsWithStats((alpha > .3).astype(np.uint8))
    own = cv2.dilate((label == np.argmax(stats[1:, 4]) + 1).astype(np.uint8), np.ones((5, 5), np.uint8))
    alpha = alpha * own
    z = TALL / stats[1:, 3].max()
    flat = np.dstack([color * alpha[..., None], alpha]).astype(np.float32)
    out.mkdir(parents=True, exist_ok=True)
    for n, step in enumerate(STEPS, 1):
        one = cv2.resize(bend(flat, step), None, fx=z, fy=z, interpolation=cv2.INTER_AREA)
        thin = one[..., 3].clip(0, 1)
        im = Image.fromarray(np.dstack([one[..., :3] / np.maximum(thin, 1e-3)[..., None], thin * 255]).clip(0, 255).round().astype(np.uint8))
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
        im.crop(im.getchannel("A").point(lambda v: 255 * (v > 20)).getbbox()).save(out / f"{name}-front-{n}.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
