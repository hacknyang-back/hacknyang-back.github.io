"""사이트를 _site에 만든다. 표준 라이브러리만 쓰고, 인터넷에 묻지 않는다.

    python tools/build.py

글은 content/, 버전과 날짜는 data/releases.json, 그림과 코드는 src/에서 온다.
"""
import json
import re
import shutil
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

import pictures

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "src", ROOT / "_site"
OWNER, HOME = "hacknyang-back", "https://hacknyang-back.github.io"
KST = timezone(timedelta(hours=9))
CSP = "default-src 'none'; img-src 'self'; style-src 'self'; script-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'"


def read(path):
    return json.loads((ROOT / path).read_text("utf-8"))


DATA, WIKI, OFFICE, SITE, RELEASES = read("content/cats.json"), read("content/wiki.json")["pages"], read("content/office.json")["jobs"], read("content/site.json"), read("data/releases.json")
CATS, OTHERS = DATA["cats"], DATA["others"]
BY = {c["code"]: c for c in CATS + OTHERS}
ID = {c["id"]: c for c in CATS}
e = escape


def table(name):
    text = (SRC / "office" / name).read_text("utf-8")
    return json.loads(text[text.index("= ") + 2 :].strip().rstrip(";"))


PARTS = table("parts.js")
CAST = {i: part for i, part in re.findall(r'^\s*(\w+): \{ part: "(\w+)"', (SRC / "office/cast.js").read_text("utf-8"), re.M) if i in ID}  # 맡은 제품이 있는 냥이만


# ── 작은 도구 ──
def size(path):
    """webp, png, jpg의 폭과 높이. 그림 자리를 미리 비워 화면이 밀리지 않게 한다."""
    b = path.read_bytes()
    if b[:4] == b"RIFF":
        kind = b[12:16]
        if kind == b"VP8X":
            return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
        if kind == b"VP8L":
            v = int.from_bytes(b[21:25], "little")
            return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
        return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    if b[:4] == b"\x89PNG":
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    raise ValueError(path)


def img(root, path, alt="", lazy=True, cls=""):
    w, h = size(SRC / path)
    return f'<img src="{root}{path}" alt="{e(alt)}" width="{w}" height="{h}"{" class=" + chr(34) + cls + chr(34) if cls else ""}{" loading=lazy decoding=async" if lazy else ""}>'


def day(iso):
    d = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(KST)
    return f"{d.year}년 {d.month}월 {d.day}일"


def repo(c, path=""):
    base = f"https://github.com/{OWNER}/{c['repo']}"
    file, _, anchor = path.partition("#")
    return base if not path else f"{base}#{anchor}" if file == "README.md" and anchor else f"{base}/blob/HEAD/{path}"


def release(c):
    return RELEASES["repos"].get(c.get("repo") or "")


def rgb(hex_):
    return [int(hex_[i : i + 2], 16) for i in (1, 3, 5)]


def shine(v):
    """눈에 느껴지는 밝기(WCAG)"""
    r, g, b = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in (n / 255 for n in v)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def pale(hex_, by):
    """흰색을 섞어 옅게: 제품 페이지 윗부분의 바탕"""
    return "#" + "".join(f"{round(x + (255 - x) * by):02x}" for x in rgb(hex_))


def deep(hex_, on, want=5.0):
    """바탕 on 위에서 글자로 읽힐 때까지 제품 색을 어둡게 한다. 노랑도 연두도 냥이의 색으로 읽히게."""
    v, back = rgb(hex_), shine(rgb(on))
    while (back + 0.05) / (shine(v) + 0.05) < want:
        v = [x * 0.97 for x in v]
    return "#" + "".join(f"{round(x):02x}" for x in v)


# ── 틀 ──
def page(path, title, body, *, root="", cls="", desc="", css=(), js=(), index=True, preload=""):
    url = f"{HOME}/{path}"
    sheets = "".join(f'<link rel="stylesheet" href="{root}css/{c}">' for c in ("site.css", "cats.css", *css))
    scripts = "".join(f'<script type="module" src="{root}{j}"></script>' for j in js)
    share = f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:locale" content="ko_KR"><meta property="og:url" content="{url}"><meta property="og:image" content="{HOME}/img/share.jpg"><meta name="twitter:card" content="summary_large_image">'
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#e3efb0">
{f'<link rel="canonical" href="{url}">{share}' if index else '<meta name="robots" content="noindex">'}
<link rel="icon" href="{root}img/paw.png" type="image/png">
<link rel="preload" href="{root}fonts/body.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}fonts/jua.woff2" as="font" type="font/woff2" crossorigin>
{preload}{sheets}{scripts}
<noscript><link rel="stylesheet" href="{root}css/noscript.css"></noscript>
</head>
<body class="{cls}">
{body}
</body>
</html>
"""


def top(root, here=""):
    def link(href, text, name):
        return f'<a href="{root}{href}"{" aria-current=page" if here == name else ""}>{text}</a>'

    home = root or "./"
    return f"""<header class="top">
<a class="brand" href="{home}">{img(root, "img/paw.png", lazy=False)}HackNyang</a>
<nav aria-label="사이트">{link("#cats" if root == "" else "#cats", "냥이 전체", "cats")}{link("about/", "소개", "about")}<a href="https://github.com/{OWNER}">GitHub</a></nav>
</header>"""


def bottom():
    return f"""<footer class="foot"><div class="wrap">
<p>이 사이트에는 쿠키도, 방문자를 세는 코드도 없습니다. 페이지를 보내 주는 GitHub는 접속 기록을 남길 수 있습니다.</p>
<p>버전과 날짜는 GitHub 릴리스에서 하루에 한 번 가져옵니다. {day(RELEASES["checked"])} 기준입니다.</p>
<p><a href="https://github.com/{OWNER}/{OWNER}.github.io">이 사이트를 만든 과정과 코드</a></p>
<p>Product Design: HackNyang</p>
</div></footer>"""


# ── 첫 화면 ──
def round_face(root, c, alt="", lazy=True):
    return f'<span class="ring">{img(root, f"img/face/{c['id']}.webp", alt, lazy)}</span>'


def card(c):
    """동그란 얼굴 아래로 이름, 제품, 설명, 특징. 무슨 제품인지가 먼저 읽히고 특징은 맨 아래에 작게 둔다."""
    words = "|".join(c["keywords"] + [c["product"], c["tag"]] + [w for w in c["english"].split() if len(w) > 3 and w != "Center"])
    badge = {"soon": "준비 중", "private": "비공개"}.get(c["status"])
    return f"""<li><a class="card c-{c["id"]}" href="{c["code"].lower()}/" data-find="{e(words)}" data-name="{e(c["name"])}" data-code="{c["code"]}" data-product="{e(c["product"])}" data-line="{e(c["line"])}" data-face="img/face/{c["id"]}.webp">
{round_face("", c)}<h3>{e(c["name"])}</h3>
<span class="product">{c["code"]} {e(c["product"])}</span>
<span class="text">{e(c["line"])}</span>
<span class="trait">{e(c["trait"])}</span>{f'<span class="badge">{badge}</span>' if badge else ""}</a></li>"""


def mate(root, c):
    return f'<li><a class="mate c-{c["id"]}" href="{root}{c["code"].lower()}/">{round_face(root, c)}<span><b>{e(c["name"])}</b><span class="product">{c["code"]} {e(c["product"])}</span></span></a></li>'


def making():
    """우리는 이렇게 만듭니다: 그림 두 장과 한두 줄"""
    who = {i: (i, ID[i]["color"]) for i in ("aegis", "prism", "scout", "noah", "snap")}
    ring = [who[i] for i in ("aegis", "prism", "scout", "noah")]
    link = {c["id"]: repo(c) for c in OTHERS}
    return f"""<section class="making" id="making"><div class="wrap"><h2>우리는 이렇게 만듭니다</h2>
<figure>{pictures.ring_wide(ring)}{pictures.ring_tall(ring)}
<figcaption>HKC는 배운 것을 모아 두는 지식 센터이고 공개하지 않습니다. HSF는 제품들이 함께 쓰는 화면 디자인입니다. <a href="{link["hsf"]}">HSF 보기</a></figcaption></figure>
<h3>기록 세 가지가 없으면 <span>새 버전이 나가지 못합니다</span></h3>
<figure>{pictures.gate_wide(who["snap"])}{pictures.gate_tall(who["snap"])}
<figcaption>서두르면 빼먹기 쉬워서, 올리는 순간에 발행 문이 확인합니다. 누구나 자기 저장소에 달 수 있습니다. <a href="{link["kit"]}">발행 문 세트 보기</a></figcaption></figure>
</div></section>"""


def wiki():
    at = {p["id"]: (round(480 + p["at"][0] * 400), round(168 + p["at"][1] * 172)) for p in WIKI}
    lines, seen = "", set()
    for p in WIKI:
        for q in p["links"]:
            if frozenset((p["id"], q)) not in seen:
                seen.add(frozenset((p["id"], q)))
                (x1, y1), (x2, y2) = at[p["id"]], at[q]
                lines += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" data-a="{p["id"]}" data-b="{q}"/>'
    dots = "".join(f'<g data-page="{p["id"]}"><circle class="hit" cx="{at[p["id"]][0]}" cy="{at[p["id"]][1]}" r="26"/><circle cx="{at[p["id"]][0]}" cy="{at[p["id"]][1]}" r="{6 + len(p["links"])}"/><text x="{at[p["id"]][0]}" y="{at[p["id"]][1] + 28}">{e(p["short"])}</text></g>' for p in WIKI)
    title, articles = {p["id"]: p["title"] for p in WIKI}, ""
    for p in WIKI:
        near = list(dict.fromkeys(p["links"] + [q["id"] for q in WIKI if p["id"] in q["links"]]))
        c = ID[p["cat"]]
        articles += f"""<article id="w-{p["id"]}" hidden><h3 tabindex="-1">{e(p["title"])}</h3><p>{e(p["body"])}</p>
<p class="from">{e(c["name"])}({c["code"]})의 <a href="{repo(c, p["src"])}">공개 문서</a>에서 골라 새로 풀어 쓴 글입니다.</p>
<div class="near-pages" role="group" aria-label="이어진 쪽">{"".join(f'<button type="button" data-page="{n}">{e(title[n])}</button>' for n in near)}</div></article>"""
    return f"""<dialog id="wiki" aria-labelledby="wiki-t"><div>
<header><div><h2 id="wiki-t">네오가 읽는 지식 위키</h2><p class="lead">점 하나가 배운 것 하나입니다. 눌러서 이어진 쪽을 따라가 보세요. 공개 문서에서 고른 예시입니다.</p></div><button type="button" data-close>닫기</button></header>
<svg class="net" viewBox="0 0 960 350" aria-hidden="true">{lines}{dots}</svg>
{articles}
<p class="dlinks"><a class="btn" href="hkc/">네오가 맡은 지식 센터 소개</a></p>
</div></dialog>"""


def home():
    spots = "".join(f'<a class="spot s-{i}" href="{ID[i]["code"].lower()}/" data-cat="{i}" data-name="{e(ID[i]["name"])}" data-product="{e(ID[i]["product"])}" data-line="{e(ID[i]["line"])}" data-face="img/face/{i}.webp"><span class="sr">{e(ID[i]["name"])}, {e(ID[i]["product"])}</span></a>' for i in CAST)
    rooms = "".join(f"""<section class="room{" wide" if r["id"] == "hall" else ""}"><header><h2>{e(r["name"])}</h2><p>{e(r["about"])}</p></header><ul>{"".join(card(c) for c in CATS if c["room"] == r["id"])}</ul></section>""" for r in DATA["rooms"])
    body = f"""<a class="skip" href="#cats">냥이 카드로 바로 가기</a>
<div class="hero">
{top("")}
<main class="floor">
<div class="say"><h1>{e(SITE["heading"])}</h1><p>{e(SITE["lead"])}</p></div>
<div class="find" id="find" role="search">
<div class="box"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>
<input id="q" type="search" autocomplete="off" spellcheck="false" enterkeyhint="go" placeholder="무엇을 하고 싶나요?" aria-label="냥이 찾기" aria-controls="found"><button type="button" id="clear" hidden>지우기</button></div>
<div class="words" role="group" aria-label="찾기 예시">{"".join(f'<button type="button">{e(w)}</button>' for w in SITE["examples"])}</div>
<div class="found" id="found" hidden></div><p class="sr" id="count" role="status"></p>
</div>
<div class="stage" id="stage"><div class="world" id="world">
<picture><source media="(min-width: 1100px) and (min-resolution: 1.5dppx), (min-width: 2100px)" srcset="office/base-3952.webp"><img id="picture" src="office/base-2400.webp" width="3952" height="1752" fetchpriority="high" alt="고양이들이 함께 일하는 넓은 사무실. 가운데 위에서 아르콘이 지휘봉을 들고, 오른쪽 서재에서 별 모자를 쓴 네오가 커다란 책 위에 앉아 있다"></picture>
<canvas id="moving" aria-hidden="true"></canvas>{spots}</div>
<div class="tip" id="tip" role="status" hidden><b></b><i></i><p></p><small>한 번 더 누르면 열려요</small></div>
<button type="button" class="enlarge" id="enlarge" aria-haspopup="dialog" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/></svg>크게 보기</button></div>
<div class="now"><p class="line" id="line">아르콘이 일을 나누고, 네오가 지식을 건네요</p>
<p class="hint"><span>예시로 움직이는 화면</span><span class="order">아르콘의 지시</span><span class="know">네오의 지식</span></p>
<button type="button" class="pause" id="pause"><span>멈추기</span></button></div>
</main></div>
<div class="plan" id="cats"><div class="wrap">{rooms}</div></div>
{making()}
<dialog id="big" aria-label="사무실 크게 보기"><button type="button" class="shut" data-close>닫기</button>
<div class="pan" id="pan"><div class="field" id="field"></div></div><p class="swipe" id="swipe">손가락으로 밀어서 구경하세요</p></dialog>
<dialog id="board" aria-labelledby="board-t"><div>
<header><div><h2 id="board-t">아르콘의 지휘판</h2><p class="lead">지금 누가 무슨 일을 하는지 보여 주는 예시입니다. 실제 작업 기록이 아닙니다.</p></div><button type="button" data-close>닫기</button></header>
<ul id="jobs"></ul><p id="nojobs">아직 맡은 일이 없어요. 화면이 움직이기 시작하면 여기에 나타나요.</p>
<template id="job"><li><img src="img/paw.png" alt="" width="58" height="58"><div><b></b><q></q></div><span></span></li></template>
<p class="dlinks"><a class="btn plain" href="mao/">아르콘이 맡은 프로그램 보기</a></p>
</div></dialog>
{wiki()}
{bottom()}"""
    return page("", "HackNyang, 서버와 보안을 맡은 고양이들", body, cls="home", desc=SITE["description"], css=("spots.css",), js=("js/find.js", "office/stage.js"),
                preload='<link rel="modulepreload" href="office/paint.js">')


# ── 제품 ──
def product(c):
    root, r, lower = "../", release(c), c["code"].lower()
    buttons = ""
    if c.get("repo"):
        if r:  # 나중에 '바로 받기'(Windows)와 '설치 가이드'(Linux)를 더할 자리: 지금은 GitHub의 릴리스로만 보낸다
            buttons += f'<a class="btn main" href="{e(r["url"])}">GitHub에서 받기</a>'
        buttons += f'<a class="btn{"" if r else " main"}" href="{repo(c)}">GitHub에서 보기</a>'
    note = {"private": "비공개로 만드는 중이라 소개만 합니다", "soon": '<span class="chip">준비 중</span> 아직 받을 수 있는 버전이 없습니다'}.get(c["status"])
    note = note or f"최신 버전 {e(r['version'])}{', 초기 버전입니다' if c['status'] == 'early' else ''}"
    seat = img(root, f"img/seat/{c['id']}.webp", f"사무실에서 본 {c['name']}의 자리", lazy=False, cls="seat")
    shots = ""
    for i, s in enumerate(c.get("shots", []), 1):
        path = f"img/shot/{lower}-{i}.webp"
        w, h = size(SRC / path)
        shots += f'<li{" class=tall" if h > w else ""}><figure><a href="{root}{path}">{img(root, path, s["alt"])}</a><figcaption>{e(s["cap"])}</figcaption></figure></li>'
    done, nxt = ("".join(f"<li>{e(x)}</li>" for x in c.get(k, [])) for k in ("done", "next"))
    parts = [
        f'<p class="who">{e(c["who"])}</p>',
        f'<section><h2>{"만들려는 일" if c["id"] == "noah" else "만들고 있는 일" if c["status"] == "soon" else "하는 일"}</h2><ul class="tasks">{"".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in c["tasks"])}</ul></section>',
        f'<section class="notes"><h2>알아 두세요</h2><ul>{"".join(f"<li>{e(n)}</li>" for n in c["notes"])}</ul></section>',
        f'<section><h2>화면</h2><ul class="shots">{shots}</ul></section>' if shots else "",
        f'<section><h2>쓰는 모습</h2><video controls preload="none" src="{root}{e(c["video"])}"></video></section>' if c.get("video") else "",
        f'<section><h2>로드맵</h2><div class="road"><div class="done"><h3>된 것</h3><ul>{done}</ul></div><div><h3>다음에 할 것</h3><ul>{nxt}</ul></div></div><p class="more"><a href="{repo(c, c["roadmap"])}">저장소에서 자세히 보기</a></p></section>' if done else "",
        f'<section><h2>이렇게 만들었어요</h2><ul class="links">{"".join(f"<li><a href={chr(34)}{repo(c, p)}{chr(34)}>{e(n)}</a></li>" for n, p in c["made"])}</ul></section>' if c.get("made") else "",
    ]
    side = ""
    if c.get("env"):
        side += f'<section><h2>{"지금 상태" if c["id"] == "noah" else "필요한 환경"}</h2><dl>{"".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in c["env"])}</dl></section>'
    if c["status"] == "private":
        side += "<section><h2>받는 방법</h2><p>공개하지 않은 제품이라 받을 수 없습니다.</p></section>"
    elif not r:
        side += f"<section><h2>받는 방법</h2><p>아직 받을 수 있는 버전이 없습니다. 나오면 이 자리에서 알려 드리겠습니다.</p></section>"
    else:
        how = f'<p><a href="{repo(c, "README.md#" + c["install"])}">설치하는 순서 보기</a></p>' if c.get("install") else ""
        side += f'<section><h2>받는 방법</h2><p>GitHub의 릴리스 페이지에서 받습니다.</p><p><a href="{e(r["url"])}">{e(r["version"])} 받으러 가기</a></p>{how}</section>'
    room = next(x for x in DATA["rooms"] if x["id"] == c["room"])
    mates = "".join(mate(root, m) for m in CATS if m["room"] == c["room"] and m is not c)
    body = f"""<a class="skip" href="#main">본문으로 바로 가기</a>
{top(root)}
<main id="main">
<div class="head c-{c["id"]}"><div class="wrap">{round_face(root, c, f"{c['name']}의 얼굴", lazy=False)}
<div><h1>{e(c["name"])}</h1><p class="product">{c["code"]} {e(c["product"])} <span lang="en">{e(c["english"])}</span></p>
<p class="line">{e(c["line"])}</p>
<p class="go">{buttons}<span class="ver">{note}</span></p></div>
{seat}</div></div>
<div class="wrap cols c-{c["id"]}"><div>{"".join(parts)}</div><aside aria-label="{e(c["name"])} 받기와 환경">{side}</aside></div>
<section class="mates"><div class="wrap"><h2>{e(room["name"])}의 다른 냥이</h2><ul>{mates}</ul></div></section>
</main>
{bottom()}"""
    return page(f"{lower}/", f"{c['name']} {c['code']}, {c['product']} | HackNyang", body, root=root, cls="sheet", desc=c["line"])


def about():
    a, root = SITE["about"], "../"

    def chip(code):
        c = BY[code]
        return f'<a href="{root}{code.lower()}/">{img(root, f"img/face/{c["id"]}.webp")}{e(c["name"])} {code}</a>'

    parts = [
        f'<section class="wrap"><h2>세 가지 약속</h2><ul class="promise">{"".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>" for t, p in a["promises"])}</ul></section>',
        f'<section class="wrap"><h2>무엇부터 볼까요?</h2><ul class="paths">{"".join(f"<li><h3>{e(t)}</h3><div>{''.join(map(chip, codes))}</div></li>" for t, codes in a["paths"])}</ul></section>',
        f'<section class="wrap"><h2>만든 사람</h2>{"".join(f"<p>{e(p)}</p>" for p in a["story"])}</section>' if a["story"] else "",
        f'<section class="wrap"><h2>강의</h2><ul class="promise">{"".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>" for t, p in a["lectures"])}</ul></section>' if a["lectures"] else "",
        f'<section class="wrap"><h2>연락하기</h2><p>{e(a["contact"])}</p></section>' if a["contact"] else "",
    ]
    body = f"""<a class="skip" href="#main">본문으로 바로 가기</a>
{top(root, "about")}
<main id="main">
<div class="intro"><div class="wrap"><div><h1>왜 고양이가 서버를 지키나요?</h1>{"".join(f"<p>{e(p)}</p>" for p in a["why"])}</div>
<img src="../img/share.jpg" alt="고양이들이 일하는 사무실" width="1200" height="630"></div></div>
{"".join(parts)}</main>
{bottom()}"""
    return page("about/", "HackNyang 소개", body, root=root, cls="about sheet", desc="HackNyang의 프로그램을 왜 만들었고, 무엇을 약속하며, 어떤 냥이부터 보면 좋은지 소개합니다.")


def lost():
    body = f"""{top("/")}<main class="lost">{img("/", "img/seat/trace.webp", "보라색 의자에 앉아 휴대폰을 들여다보는 트레이스", lazy=False)}<h1>이 자리에는 냥이가 없어요</h1><p>주소가 바뀌었거나 잘못 적혔습니다.</p><p><a class="btn" href="/">사무실로 돌아가기</a></p></main>{bottom()}"""
    return page("404.html", "찾을 수 없는 페이지 | HackNyang", body, root="/", cls="sheet", index=False)


# ── 만든 CSS와 자료 ──
def cats_css():
    out = "".join(f".c-{c['id']} {{ --c: {c['color']}; --deep: {deep(c['color'], pale(c['color'], 0.8))}; --pale: {pale(c['color'], 0.8)}; }}\n" for c in CATS)
    return out + ".c-prism .ring { background: conic-gradient(#ff4d5e, #ffb020, #4cd07d, #4aa8ff, #8f5cff, #ff4d5e); }\n"


def spots_css():
    (w, h), (vx, vy, vw, vh) = PARTS["size"], PARTS["view"]

    def rule(name, x, y, dx, dy):
        return f"{name} {{ left: {x / w:.3%}; top: {y / h:.3%}; width: {dx / w:.3%}; height: {dy / h:.3%}; }}\n"

    out = rule("#moving", vx, vy, vw, vh)
    for cat, part in CAST.items():
        p = PARTS["path"][part]["body"]
        x0, x1, y0, y1 = min(p[::2]), max(p[::2]), min(p[1::2]), max(p[1::2])
        out += rule(f".s-{cat}", x0, y0, x1 - x0, y1 - y0)
    return out


def data_js():
    names = {i: ID[i]["name"] for i in CAST}
    pages = [{k: p.get(k) for k in ("id", "title", "at", "links", "start")} for p in WIKI]
    return "// tools/build.py가 content/에서 만든 파일이다. 손으로 고치지 않는다.\n" + "".join(f"export const {k} = {json.dumps(v, ensure_ascii=False)};\n" for k, v in (("NAMES", names), ("JOBS", OFFICE), ("PAGES", pages)))


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(SRC, OUT, ignore=shutil.ignore_patterns("glyphs.txt"))
    (OUT / "data").mkdir()
    shutil.copy(ROOT / "data/releases.json", OUT / "data/releases.json")
    files = {"index.html": home(), "about/index.html": about(), "404.html": lost(), "css/cats.css": cats_css(), "css/spots.css": spots_css(), "office/data.js": data_js(),
             "css/noscript.css": ".find, .now, #moving { display: none; }\n", ".nojekyll": "", "robots.txt": f"User-agent: *\nAllow: /\nSitemap: {HOME}/sitemap.xml\n"}
    files |= {f"{c['code'].lower()}/index.html": product(c) for c in CATS}
    urls = "".join(f"<url><loc>{HOME}/{p}</loc></url>" for p in ["", "about/"] + [f"{c['code'].lower()}/" for c in CATS])
    files["sitemap.xml"] = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'
    for name, text in files.items():
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(text, "utf-8", newline="\n")
    print(f"페이지 {sum(n.endswith('.html') for n in files)}장을 _site에 만들었습니다")


if __name__ == "__main__":
    main()
