"""첫 화면 아래의 그림 두 장: 한 바퀴 도는 길과 발행 문. SVG 글자를 돌려준다.

넓은 화면용(wide)과 휴대폰용(tall)을 따로 그린다. 냥이는 새로 그리지 않고 카드의 얼굴 그림을 그대로 쓴다.
style 속성은 CSP가 막으므로 모두 표현 속성으로 적는다.
"""
say, up, latin = str, "", 0.5  # build.py가 바꿔 준다. say: 글을 지금 만드는 언어로, up: 다른 언어의 쪽에서 그림이 있는 곳까지, latin: 그 언어의 둥근 글꼴에서 로마자 한 자의 폭
INK, ROAD, GRASS, TUFT = "#3b2519", "#5d5048", "#dcebaf", "#9dba62"
PLUM, BLUE, RED, NOTE, GREEN, CREAM = "#5a3f9e", "#2457c5", "#cf3f2a", "#ffe07a", "#27834a", "#fffaf0"
JUA = ' font-family="Jua"'


def text(x, y, s, size=18, anchor="middle", fill=INK, bold=True, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}{extra}>{say(s) if isinstance(s, str) else s}</text>'


def fit(size, room, *words):
    """글이 자리(room)보다 길면 글자를 줄인다. 나란히 놓는 글은 함께 넣어서 크기를 맞춘다. 폭은 가나와 한자, 한글, 키릴 글자, 로마자, 빈칸의 차례로 어림한다."""
    wide = lambda s: sum(1 if "\u3000" < c < "\ua000" else 0.86 if c >= "가" else 0.6 if "\u0400" <= c < "\u0530" else 0.3 if c in " ,.;" else latin for c in say(s))
    rooms = room if isinstance(room, tuple) else (room,) * len(words)
    return min([size] + [int(2 * r / wide(w)) / 2 for r, w in zip(rooms, words)])


def path(d, stroke=INK, width=2.5, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def rect(x, y, w, h, fill=CREAM, stroke=INK, width=2.5, rx=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def tufts(spots):
    return "".join(path(f"M{x} {y}q-2 -8 -5 -10M{x} {y}q0 -9 1 -12M{x} {y}q3 -7 6 -9", TUFT, 2) for x, y in spots)


def head(points, fill):
    """화살촉. 점 세 개를 직접 적어 어느 브라우저에서나 같은 모양이 나오게 한다."""
    return f'<path d="M{points}z" fill="{fill}"/>'


class Drawing:
    def __init__(self, name, w, h, alt):
        self.name, self.w, self.h, self.alt, self.body = name, w, h, alt, f'<rect width="{w}" height="{h}" fill="{GRASS}"/>'

    def add(self, *parts):
        self.body += "".join(parts)

    def cat(self, x, y, who, r=40):
        """카드와 같은 둥근 얼굴"""
        i, color = who
        self.add(f'<circle cx="{x}" cy="{y}" r="{r + 5}" fill="{color}" stroke="{INK}" stroke-width="2.5"/>',
                 f'<image href="{up}img/face/{i}.webp" x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" clip-path="url(#{self.name}-round)"/>')

    def html(self, cls):
        clip = f'<defs><clipPath id="{self.name}-round" clipPathUnits="objectBoundingBox"><circle cx=".5" cy=".5" r=".5"/></clipPath></defs>'
        return f'<svg class="{cls}" viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{say(self.alt)}">{clip}{self.body}</svg>'


def door(x, y, label, deep, w=112, fill=PLUM, size=20):
    """길을 가로지르는 문. y는 길의 위쪽, deep은 길의 폭."""
    legs = "".join(f'<rect x="{a}" y="{y - 58}" width="13" height="{deep + 68}" rx="3" fill="{fill}" stroke="{INK}" stroke-width="2"/>' for a in (x - w / 2, x + w / 2 - 13))
    return legs + rect(x - w / 2 - 9, y - 96, w + 18, 42, fill, width=2.5) + text(x, y - 68, label, size, fill="#fff")


def library(x, y, w=150):
    """HKC. (x, y)는 바닥 가운데."""
    a = x - w / 2
    books = "".join(f'<rect x="{a + 10 + i * 9}" y="{y - 64}" width="7" height="24" fill="{c}"/><rect x="{a + w - 17 - i * 9}" y="{y - 64}" width="7" height="24" fill="{c}"/>' for i, c in enumerate((BLUE, "#e8a33d", "#5b9c57", BLUE, "#c95b4a")))
    shelf = f'<path d="M{a + 8} {y - 39}h48M{a + w - 56} {y - 39}h48" stroke="{INK}" stroke-width="2.5"/>'
    return path(f"M{a - 12} {y - 76}L{x} {y - 122}L{a + w + 12} {y - 76}z", fill=BLUE) + rect(a, y - 76, w, 76, rx=2) + text(x, y - 85, "HKC", 19, fill="#fff") + books + shelf + f'<rect x="{x - 13}" y="{y - 34}" width="26" height="34" fill="{INK}"/>'


def paper(x, y, k=1, tilt=-3):
    """배운 것을 적은 쪽지"""
    lines = "".join(f'<circle cx="-31" cy="{-19 + i * 19}" r="3.5" fill="{INK}"/><path d="M-20 {-19 + i * 19}H{(32, 22, 28)[i]}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for i in range(3))
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({k})"><rect x="-46" y="-38" width="92" height="76" rx="3" fill="{NOTE}" stroke="{INK}" stroke-width="2.5"/>{lines}</g>'


def lens(x, y, r=58, kx=1, ky=-1):
    q = r * 0.71
    return path(f"M{x + kx * q} {y + ky * q}l{kx * 36} {ky * 36}", INK, 14) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".18" stroke="{INK}" stroke-width="8"/>'


def tick(x, y, k=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{15 * k}" fill="{GREEN}" stroke="#fff" stroke-width="2.5"/>' + path(f"M{x - 6 * k} {y}l{4.5 * k} {5 * k} {8 * k} {-10 * k}", "#fff", 3.4 * k)


def flag(x, y):
    return path(f"M{x} {y}v-54", INK, 4.5) + path(f"M{x + 2} {y - 54}h52l-11 14 11 14h-52z", INK, 2, RED)


def sign(x, y, n, verb, sub, size=37, small=18.5, left=False):
    """번호, 큰 글, 작은 글. left면 x에서 시작하고 아니면 가운데에 놓는다."""
    wide = sum(1 if "\u3000" < c < "\ua000" else 0.86 if c > "가" else 0.6 if c > "\u0400" else latin for c in say(verb)) * size
    a = x if left else x - (wide + size * 0.5 + 14) / 2 + size * 0.5
    r = size * 0.5
    return (f'<circle cx="{a:.0f}" cy="{y - size * 0.33:.0f}" r="{r:.0f}" fill="{PLUM}"/>' + text(round(a), round(y - size * 0.33 + size * 0.21), n, round(size * 0.6), fill="#fff", bold=False, extra=JUA)
            + text(round(a + r + 12), y, verb, size, "start", bold=False, extra=JUA) + text(round(a - r) if left else x, round(y + small * 1.7), sub, small, "start" if left else "middle"))


RING = "둥근 길을 한 바퀴 도는 그림입니다. 먼저 지식 센터 HKC에서 앞서 배운 것을 읽고, 공통 디자인 HSF로 만들고, 시험과 보안 점검을 하고, 배운 것을 적어 남깁니다. 발행 문을 지나면 공개되고, 적은 것은 HKC로 돌아가 다음 제품이 읽습니다."
GATE = "발행 문 그림입니다. 새 버전에 배운 것 세 줄, 시험, 보안 점검이라는 기록 세 장이 차례로 쌓이고, 세 장이 모두 있으면 발행 문을 지나 공개됩니다. 하나라도 빠지면 무엇이 빠졌는지 알려 주고 돌려보냅니다."


VERBS, END = ("읽고", "만들고", "점검하고", "남깁니다"), ("배운 것이 다음 제품의", "출발선이 됩니다")


def ring_wide(cats):
    d = Drawing("rw", 1080, 650, RING)
    left, right, up, down, bend, road = 110, 970, 190, 490, 120, 66
    loop = f"M{left + bend} {up}H{right - bend}A{bend} {bend} 0 0 1 {right} {up + bend}V{down - bend}A{bend} {bend} 0 0 1 {right - bend} {down}H{left + bend}A{bend} {bend} 0 0 1 {left} {down - bend}V{up + bend}A{bend} {bend} 0 0 1 {left + bend} {up}z"
    dash = f' stroke="{CREAM}" stroke-width="4" stroke-dasharray="24 20" fill="none"'
    d.add(tufts([(52, 120), (1016, 96), (556, 262), (904, 424), (186, 300), (1024, 596), (660, 424), (40, 588), (1040, 350)]))
    d.add(f'<path d="M{left + bend} {down}H-40" stroke="{ROAD}" stroke-width="{road}" fill="none"/><path d="{loop}" fill="none" stroke="{ROAD}" stroke-width="{road}"/><path d="{loop}"{dash}/><path d="M{left + bend - 40} {down}H-40"{dash}/>')
    for x, y, turn in ((490, up, 0), (right, 346, 90), (668, down, 180), (392, down, 180), (left, 418, 270)):
        d.add(f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-17" y="-16" width="34" height="32" fill="{ROAD}"/>{path("M-7 -11L7 0L-7 11", CREAM, 6)}</g>')
    # 읽고
    d.add(library(430, 400, 156), path("M404 284C394 258 372 246 348 240", BLUE, 4.5), head("336 236L354 230L350 250", BLUE), paper(300, 268, 0.62, 5))
    d.cat(300, up, cats[0])
    d.add(sign(300, 78, 1, "읽고", "앞서 배운 것부터"))
    # 만들고
    d.add(door(612, up - 33, "HSF", road, 100, RED))
    d.cat(790, up, cats[1])
    d.add(sign(790, 78, 2, "만들고", "함께 쓰는 디자인으로"))
    # 점검하고
    d.cat(800, down, cats[2], 42)
    d.add(lens(800, down), tick(758, down - 44), sign(800, 592, 3, "점검하고", "시험과 보안 점검까지"))
    # 남긴다
    d.add(paper(530, down, 1.05), path("M536 438C534 412 528 394 518 380", BLUE, 4.5), head("511 368L528 374L512 386", BLUE), sign(530, 592, 4, "남깁니다", "배운 것과 고친 것을"))
    d.add(door(250, down - 33, "발행 문", road, 116), text(250, 566, "기록이 빠지면", 18.5), text(250, 592, "열리지 않아요", 18.5))
    d.add(f'<rect x="6" y="{down - 15}" width="74" height="30" fill="{ROAD}"/>', text(43, down + 7, "공개", 21, fill="#fff"), flag(34, down - 33))
    # 가운데
    end = fit(32, 356, *END)
    d.add(text(752, 322, END[0], end, bold=False, extra=JUA), text(752, 364, END[1], end, bold=False, extra=JUA))
    d.cat(left, 316, cats[3])
    d.add(rect(left - 52, 362, 104, 30, width=2, rx=15), text(left, 383, "다음 제품", 17))
    return d.html("wide")


def ring_tall(cats):
    """휴대폰용. 카톡에서 열면 보이는 곳이 360x595쯤이라, 제목과 그림이 그 안에 함께 들어오게 단계 사이를 붙였다."""
    d = Drawing("rt", 390, 622, RING)
    x, road, side, rooms = 52, 58, 292, (80, 88, 104, 102)  # rooms: 큰 글 넷의 오른쪽에 그림이 있어서 쓸 수 있는 폭
    pull = next((n for n in range(0, 17, 4) if fit(29, tuple(r + n for r in rooms), *VERBS) == 29), 17)  # 글이 길면 길 쪽으로 당기고, 그래도 길면 줄인다
    at, size = 122 - pull, fit(29, tuple(r + pull for r in rooms), *VERBS)
    under = int(at - size / 2)
    d.add(f'<rect x="{x - road / 2}" width="{road}" height="622" fill="{ROAD}"/><path d="M{x} 0V622" stroke="{CREAM}" stroke-width="4" stroke-dasharray="20 18"/>', tufts([(112, 124), (346, 480)]))
    # 적은 것이 HKC로 돌아가는 길을 먼저 깔아 다른 그림의 뒤로 보낸다
    d.add(path("M338 424C366 418 374 402 374 378V130C374 108 370 98 364 92", BLUE, 4.5), head("356 82L373 87L359 100", BLUE))
    d.cat(x, 46, cats[0], 31)
    d.add(sign(at, 52, 1, "읽고", "앞서 배운 것부터", size, 17.5, True), library(300, 128, 112))
    d.add(sign(at, 176, 2, "만들고", "함께 쓰는", size, 17.5, True), text(under, 230, "디자인으로", 17.5, "start"), door(side, 236, "HSF", 10, 84, RED, 18))
    d.cat(side, 222, cats[1], 27)
    d.add(sign(at, 290, 3, "점검하고", "시험과", size, 17.5, True), text(under, 344, "보안 점검까지", 17.5, "start"))
    d.cat(side + 2, 314, cats[2], 31)
    d.add(lens(side + 2, 314, 42), tick(side - 21, 281))
    d.add(sign(at, 404, 4, "남깁니다", "배운 것과", size, 17.5, True), text(under, 458, "고친 것을", 17.5, "start"), paper(side + 2, 418, 0.86))
    d.add(door(x, 574, "발행 문", -20, 82, size=18), text(118, 502, "기록이 빠지면", 17.5, "start"), text(118, 527, "열리지 않아요", 17.5, "start"))
    d.add(f'<rect x="{x - 29}" y="581" width="58" height="28" fill="{ROAD}"/>', text(x, 602, "공개", fit(20, 54, "공개"), fill="#fff"), flag(102, 608))
    end = fit(26, (230, 232), *END)
    d.add(text(270, 572, END[0], end, bold=False, extra=JUA), text(270, 604, END[1], end, bold=False, extra=JUA))
    return d.html("tall")


THREE = (("배운 것 세 줄", "정한 것, 실수한 것, 남길 말"), ("시험", "정말 도는지 돌려 보고"), ("보안 점검", "약점을 찾아 고치고"))


def slips(x, y, n, h=29):
    """버전 위에 쌓이는 기록. y는 맨 아래 장의 밑."""
    w, size = (112, 16.5) if say("시험") == "시험" else (124, fit(15, 114, *(a for a, _ in THREE)))  # 다른 언어는 글이 길다
    return "".join(rect(x - w / 2, y - (i + 1) * (h + 2), w, h, NOTE, width=2, rx=4) + text(x, y - (i + 1) * (h + 2) + 20.5, THREE[i][0], size) for i in range(n))


def gate_wide(cat):
    d = Drawing("gw", 1080, 452, GATE)
    top, road, stops, gate = 214, 72, (150, 372, 594), 806
    mid = top + road / 2
    d.add(tufts([(38, 150), (262, 176), (484, 160), (60, 420), (1044, 150), (950, 420), (700, 170)]))
    d.add(f'<rect y="{top}" width="1080" height="{road}" fill="{ROAD}"/><path d="M0 {mid}H1080" stroke="{CREAM}" stroke-width="4" stroke-dasharray="24 20"/>')
    size = fit(29, 195, *(a for a, _ in THREE))
    for i, x in enumerate(stops):
        d.add(sign(x, 50, i + 1, *THREE[i], size, 17.5), slips(x, mid - 46, i + 1))
        d.cat(x, mid, cat, 38)
    d.add(door(gate, top, "발행 문", road, 124))
    d.cat(972, mid, cat, 38)
    d.add(flag(1012, mid - 22), text(972, 90, "공개", 29, bold=False, extra=JUA), text(972, 121, "누구나 받을 수 있어요", 17.5))
    d.add(path(f"M{gate} {top + road + 18}V356Q{gate} 376 {gate - 20} 376H170Q150 376 150 356V{mid + 74}", RED, 5), head(f"150 {mid + 56}L162 {mid + 78}L138 {mid + 78}", RED))
    d.add(text(478, 414, "하나라도 빠지면, 무엇이 빠졌는지 알려 주고 돌려보냅니다", 21))
    return d.html("wide")


def gate_tall(cat):
    d = Drawing("gt", 390, 506, GATE)
    x, road = 74, 64
    d.add(f'<rect x="{x - road / 2}" width="{road}" height="506" fill="{ROAD}"/><path d="M{x} 0V506" stroke="{CREAM}" stroke-width="4" stroke-dasharray="20 18"/>', tufts([(350, 326), (166, 494)]))
    size = fit(26, (172, 148, 125), *(a for a, _ in THREE))  # 오른쪽 끝의 초록 표시가 하나씩 늘어난다
    for i, y in enumerate((46, 136, 226)):
        d.cat(x, y, cat, 33)
        d.add(sign(150, y + 2, i + 1, *THREE[i], size, 17, True), "".join(tick(364 - j * 24, y - 7, 0.7) for j in range(i + 1)))
    d.add(door(x, 378, "발행 문", -8, 92, size=18), text(160, 330, "세 가지가 모두 있어야", 17.5, "start"), text(160, 355, "문이 열려요", 17.5, "start"))
    d.cat(x, 450, cat, 33)
    d.add(flag(130, 456), text(200, 446, "공개", 29, "start", bold=False, extra=JUA), text(200, 474, "누구나 받을 수 있어요", 17, "start"))
    return d.html("tall")
