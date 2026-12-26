"""분홍 바탕에 네 장면이 나란히 있는 걷는 그림에서 고양이만 오려 낸다(Pillow, numpy, opencv-python 필요).

    python tools/steps.py <그림.png> <이름> <재료 폴더>/walk [장면 차례, 예: 1324] [입의 네모, 예: 530,338,592,384] [서 있는 키, 예: 338]

1. 가장자리에서 이어진 분홍을 바탕으로 본다. 귀 안쪽과 발바닥의 분홍은 선 안에 있어서 남는다
2. 선과 바탕이 섞인 테두리 점은 얼마나 섞였는지 셈해 그만큼만 투명하게 한다. 그래야 분홍 테두리가 안 남는다
3. 큰 덩어리 넷만 남긴다. 그림 구석의 작은 표시는 덩어리가 작아서 빠진다
4. 입의 네모를 주면 그 안에 든 장면의 다문 입을 다른 장면에도 붙인다. 벌린 입과 다문 입이 번갈아 나오면 걸을 때 입이 깜빡인다
   다문 입으로 서 있는 장면에 벌린 입을 붙인 그림도 하나 더 만든다(<이름>-hello). 인사할 때 쓴다
5. 네 장을 같은 비율로 줄인다. 높이가 달라지면 걸을 때 커졌다 작아졌다 한다
   기지개나 점프처럼 키가 다른 장면은 같은 고양이가 서 있을 때의 키(그림의 점)를 줘서 걷는 그림과 비율을 맞춘다
6. 장면 차례에 이름을 쉼표로 적으면(예: stretch,crouch,leap,land) 번호 대신 그 이름을 붙인다
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

TALL = 201  # 줄인 뒤의 키. 이미 걷고 있는 여섯 마리와 같다


def cut(rgb):
    a = rgb.astype(np.float32)
    ground = cv2.GaussianBlur(cv2.medianBlur(rgb, 5), (0, 0), 3).astype(np.float32)
    plain = np.median(rgb[:40].reshape(-1, 3), 0)
    near = (np.abs(a - plain).max(2) < 26).astype(np.uint8)
    n, label = cv2.connectedComponents(near, connectivity=4)
    back = np.isin(label, np.unique(np.concatenate([label[0], label[-1], label[:, 0], label[:, -1]]))) & (near > 0)
    for i in range(1, n):  # 팔과 몸, 다리 사이에 갇힌 바탕
        one = label == i
        far = a[one].mean(0) - plain
        if not back[one].any() and one.sum() > 10 and np.abs(far).max() < 9 and far[2] > -6:  # 귀와 발바닥의 분홍은 바탕보다 파란빛이 적다
            back |= one
    ground[~back] = plain
    line = cv2.erode(rgb, np.ones((5, 5), np.uint8)).astype(np.float32)  # 둘레에서 가장 짙은 색 = 선의 색
    edge = (cv2.dilate(back.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~back
    d = ground - line
    mix = ((ground - a) * d).sum(2) / np.maximum((d * d).sum(2), 1)
    alpha = np.where(back, 0, np.where(edge, mix.clip(0, 1), 1)).astype(np.float32)
    alpha[(alpha < .08)] = 0
    k = np.maximum(alpha, .05)[..., None]
    color = np.where(edge[..., None], (a - (1 - k) * ground) / k, a).clip(0, 255)
    return color, alpha


def swap(rgb, boxes, give, take, mouth):
    """give 장면의 입을 take 장면에 붙인다. 고글의 아랫선이 겹치는 자리를 찾아 맞춘다"""
    x0, y0, x1, y1 = mouth
    dx, dy = boxes[take][0] - boxes[give][0], boxes[take][1] - boxes[give][1]
    chin = rgb[y0 - 40 : y0 + 4, x0 - 40 : x1 + 30]  # 입 위의 고글
    room = rgb[y0 - 52 + dy : y0 + 16 + dy, x0 - 70 + dx : x1 + 60 + dx]
    _, _, _, (mx, my) = cv2.minMaxLoc(cv2.matchTemplate(room, chin, cv2.TM_CCOEFF_NORMED))
    dx, dy = dx + mx - 30, dy + my - 12
    soft = np.zeros((y1 - y0, x1 - x0), np.float32)
    soft[4:-4, 4:-4] = 1
    soft = cv2.GaussianBlur(soft, (0, 0), 1.6)[..., None]
    spot = rgb[y0 + dy : y1 + dy, x0 + dx : x1 + dx]
    done = rgb.copy()
    done[y0 + dy : y1 + dy, x0 + dx : x1 + dx] = (spot * (1 - soft) + rgb[y0:y1, x0:x1] * soft).round()
    return done, [x0 + dx, y0 + dy, x1 + dx, y1 + dy]


def main(sheet, name, out, order="1234", mouth="", stand=0):
    rgb = np.asarray(Image.open(sheet).convert("RGB"))
    color, alpha = cut(rgb)
    _, label, stats, _ = cv2.connectedComponentsWithStats((alpha > .3).astype(np.uint8))
    whole = sorted(np.argsort(-stats[1:, 4])[:4] + 1, key=lambda i: stats[i, 0])
    if min(stats[i, 4] for i in whole) < 10000:
        raise SystemExit("고양이 네 마리를 찾지 못했다")
    z = TALL / (int(stand) or max(stats[i, 3] for i in whole))
    print(f"가장 큰 키 {max(stats[i, 3] for i in whole)}점")
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(one, i, color) for i, one in enumerate(order.split(","))] if "," in order else [(str(n), int(pick) - 1, color) for n, pick in enumerate(order, 1)]
    if mouth:
        face, boxes = [int(v) for v in mouth.split(",")], [stats[i][:2] for i in whole]
        shut = next(i for i in range(4) if stats[whole[i], 0] <= face[0] < stats[whole[i], 0] + stats[whole[i], 2])
        calm = rgb
        for i in range(4):
            if i != shut:
                calm, spot = swap(calm, boxes, shut, i, face)
                if i == 0:
                    first = spot
        glad, _ = swap(rgb, boxes, 0, shut, first)
        jobs = [(n, i, cut(calm)[0]) for n, i, _ in jobs] + [("hello", shut, cut(glad)[0])]
    for n, pick, color in jobs:
        x, y, w, h = stats[whole[pick]][:4]
        x, y, w, h = x - 2, y - 2, w + 4, h + 4
        own = cv2.dilate((label[y : y + h, x : x + w] == whole[pick]).astype(np.uint8), np.ones((3, 3), np.uint8))
        al = alpha[y : y + h, x : x + w] * own
        size = (round(w * z), round(h * z))
        thick = cv2.resize(color[y : y + h, x : x + w] * al[..., None], size, interpolation=cv2.INTER_AREA)  # 투명도를 곱해 줄여야 테두리에 바탕색이 안 번진다
        thin = cv2.resize(al, size, interpolation=cv2.INTER_AREA)
        rgba = np.dstack([thick / np.maximum(thin, 1e-3)[..., None], thin * 255]).clip(0, 255).round().astype(np.uint8)
        im = Image.fromarray(rgba)
        im.crop(im.getchannel("A").point(lambda v: 255 * (v > 20)).getbbox()).save(out / f"{name}-{n}.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), *sys.argv[4:7])
