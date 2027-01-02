"""사이트를 _site에 만든다. 표준 라이브러리만 쓰고, 인터넷에 묻지 않는다.

    python tools/build.py

글은 content/(다른 언어는 content/<언어>.json), 버전과 날짜는 data/releases.json, 그림과 코드는 src/에서 온다.
"""
import json
import posixpath
import re
import shutil
import sys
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
KOREAN = (DATA, WIKI, OFFICE, SITE)
TONGUES = {"ko": ("한국어", "ko_KR"), "en": ("English", "en_US"), "ja": ("日本語", "ja_JP"), "ru": ("Русский", "ru_RU"), "es": ("Español", "es_ES"), "id": ("Bahasa Indonesia", "id_ID")}  # 언어 단추에 나오는 차례
TEXTS = {x: read(f"content/{x}.json") for x in TONGUES if x != "ko"}
EN = TEXTS["en"]
CATS = DATA["cats"]
DEEP = {p.stem: read(f"content/deep/{p.name}") for p in sorted((ROOT / "content/deep").glob("*.json"))}  # 자세한 소개가 있는 제품. 아직 한국어 쪽에만 쓴다
ID = {c["id"]: c for c in CATS}
e = escape


# ── 여섯 언어 ── 한국어로 다 만든 뒤 speak("en")처럼 글을 바꿔 같은 틀로 다른 언어를 만든다
LANG, UP, USED, MISSING = "ko", "", set(), set()  # UP: 다른 언어는 en/, ja/ 안에 있어서 그림과 코드를 찾으려면 한 칸 올라간다
KEEP = {"id", "code", "color", "repo", "status", "room", "install", "roadmap", "src", "video", "cat", "page", "english"}


def t(text):
    """화면에 쓰는 글. 다른 언어에서는 content/<언어>.json에서 짝을 찾는다."""
    if LANG == "ko" or not re.search("[가-힣ㄱ-ㅎ]", text):
        return text
    pairs = TEXTS[LANG]["text"] | TEXTS[LANG]["later"]
    (USED if text in pairs else MISSING).add(text)
    return pairs.get(text, text)


def local(v, key=""):
    if key in KEEP or key == "_":
        return v
    if key == "made":
        return [[t(name), path] for name, path in v]
    if isinstance(v, dict):
        out = {k: local(x, k) for k, x in v.items() if k not in ("name", "product", "tag", "keywords") or "trait" not in v}
        if "trait" in v:  # 냥이
            i, words = v["id"], TEXTS[LANG]
            out |= {"name": words["names"][i], "product": words.get("products", {}).get(i, v["english"]), "tag": words.get("tags", {}).get(i, EN["names"][i]), "keywords": words["keywords"][i]}
        return out
    return [local(x) for x in v] if isinstance(v, list) else t(v) if isinstance(v, str) else v


def speak(lang):
    global LANG, UP, DATA, WIKI, OFFICE, SITE, CATS, OTHERS, BY, ID
    LANG, UP = lang, "" if lang == "ko" else "../"
    DATA, WIKI, OFFICE, SITE = KOREAN if lang == "ko" else map(local, KOREAN)
    CATS, OTHERS = DATA["cats"], DATA["others"]
    BY, ID = {c["code"]: c for c in CATS + OTHERS}, {c["id"]: c for c in CATS}
    pictures.say, pictures.up, pictures.latin = t, UP, 0.57 if LANG in ("ja", "ru", "es") else 0.5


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
    month = {"ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря", "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
             "id": "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember"}.get(LANG, "January February March April May June July August September October November December").split()[d.month - 1]
    return {"ko": f"{d.year}년 {d.month}월 {d.day}일", "en": f"{month} {d.day}, {d.year}", "ja": f"{d.year}年{d.month}月{d.day}日", "ru": f"{d.day} {month} {d.year} г.", "es": f"{d.day} de {month} de {d.year}", "id": f"{d.day} {month} {d.year}"}[LANG]


def folder(lang):
    """그 언어의 쪽이 들어 있는 폴더. 한국어는 맨 위에 있다."""
    return "" if lang == "ko" else f"{lang}/"


def repo(c, path=""):
    if path.startswith("http"):  # 다른 저장소의 글
        return path
    base = f"https://github.com/{OWNER}/{c['repo']}"
    file, _, anchor = path.partition("#")
    if path and (at := DEEP.get(c["code"].lower(), {}).get("at")):  # 그 글을 읽은 태그나 커밋
        return f"{base}/blob/{at}/{path}" if file != "README.md" else f"{base}#{anchor}"
    if path and c["code"] in ("DFC", "TAC", "LAC", "DAC", "SOC", "DBOC", "FAC", "SCC", "KSC", "WFC"):
        # 발행한 코드와 기본 브랜치가 다를 수 있다.
        return f"{base}/blob/{DEEP[c['code'].lower()]['version']}/{path}"
    return base if not path else f"{base}#{anchor}" if file == "README.md" and anchor else f"{base}/blob/HEAD/{path}"


def release(c):
    return RELEASES["repos"].get(c.get("repo") or "")


def state(c):
    """지금 받을 수 있는지. 정식 버전이나 시험판이 나오면 글을 고치지 않아도 이 답이 바뀐다."""
    r = release(c)
    return "private" if c["status"] == "private" else "soon" if not r else "preview" if r.get("preview") else c["status"]


def duty(a, b, soon=""):
    """하는 일 하나. 아직 되지 않는 것에는 제목 옆에 그렇게 적는다."""
    return f'<li><h3>{e(a)}{f' <span class="chip">{e(soon)}</span>' if soon else ""}</h3><p>{e(b)}</p></li>'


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
    url, fonts = f"{HOME}/{folder(LANG)}{path}", {"ja": ("body", "mark", "round", "round-ja"), "ru": ("body", "body-ru", "mark", "round"), "es": ("body", "mark", "round")}.get(LANG, ("body", "jua"))
    others = "".join(f'<link rel="alternate" hreflang="{x}" href="{HOME}/{folder(x)}{path}">' for x in TONGUES) + f'<link rel="alternate" hreflang="x-default" href="{HOME}/en/{path}">'
    early = "".join(f'<link rel="preload" href="{root}fonts/{x}.woff2" as="font" type="font/woff2" crossorigin>\n' for x in fonts)
    sheets = "".join(f'<link rel="stylesheet" href="{root}css/{c}">' for c in ("site.css", "cats.css", *css))
    scripts = "".join(f'<script type="module" src="{root}{j}"></script>' for j in js)
    share = f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:locale" content="{TONGUES[LANG][1]}"><meta property="og:url" content="{url}"><meta property="og:image" content="{HOME}/img/share.jpg"><meta name="twitter:card" content="summary_large_image">'
    return f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#e3efb0">
{f'<link rel="canonical" href="{url}">{others}{share}' if index else '<meta name="robots" content="noindex">'}
<link rel="icon" href="{root}img/paw.png" type="image/png">
{early}{preload}{sheets}{scripts}
<noscript><link rel="stylesheet" href="{root}css/noscript.css"></noscript>
</head>
<body class="{cls}">
{body}
</body>
</html>
"""


FIRST = ("ko", "en")  # 단추에 늘 보이는 언어. 나머지는 "다른 언어"를 누르면 나온다
GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></svg>'


def remark(key):
    """한국어에는 없는, 다른 언어에만 붙는 안내"""
    return "다른 언어" if LANG == "ko" and key == "other" else TEXTS[LANG]["notes"][key]


def tongues(root, path, which):
    """같은 쪽의 다른 언어로 가는 링크. 언어 이름은 그 언어로 적는다."""
    return "".join(f'<a href="{root + folder(x) + path or "./"}" lang="{x}" hreflang="{x}"{" aria-current=true" if x == LANG else ""}>{TONGUES[x][0]}</a>' for x in which)


def top(root, base="", here="", path=""):
    """root는 그림과 코드가 있는 곳, base는 이 언어의 첫 화면, path는 언어를 바꿔도 그대로 볼 쪽"""
    def link(href, text, name):
        return f'<a href="{base}{href}"{" aria-current=page" if here == name else ""}>{t(text)}</a>'

    home, now = base or "./", " aria-current=true" if LANG not in FIRST else ""
    return f"""<header class="top">
<a class="brand" href="{home}">{img(root, "img/paw.png", lazy=False)}HackNyang</a>
<nav aria-label="{t("사이트")}">{link("#cats", "냥이 전체", "cats")}{link("about/", "소개", "about")}<a href="https://github.com/{OWNER}">GitHub</a></nav>
<div class="lang" role="group" aria-label="언어 Language">{tongues(root, path, FIRST)}<button type="button" popovertarget="tongues"{now}>{GLOBE}<span>{TONGUES[LANG][0] if now else remark("other")}</span></button></div>
<div class="tongues" id="tongues" popover role="group" aria-label="{remark("other")}">{tongues(root, path, [x for x in TONGUES if x not in FIRST])}</div>
</header>"""


def bottom(root, path=""):
    return f"""<footer class="foot"><div class="wrap">
<p class="all">{tongues(root, path, TONGUES)}</p>
<p>{t("이 사이트에는 쿠키도, 방문자를 세는 코드도 없습니다. 페이지를 보내 주는 GitHub는 접속 기록을 남길 수 있습니다.")}</p>
<p>{t("버전과 날짜는 GitHub 릴리스에서 하루에 한 번 가져옵니다. {day} 기준입니다.").format(day=day(RELEASES["checked"]))}</p>
<p><a href="https://github.com/{OWNER}/{OWNER}.github.io">{t("이 사이트를 만든 과정과 코드")}</a></p>
<p>Product Design: HackNyang</p>
</div></footer>"""


# ── 첫 화면 ──
def round_face(root, c, alt="", lazy=True):
    return f'<span class="ring">{img(root, f"img/face/{c['id']}.webp", alt, lazy)}</span>'


def card(c):
    """동그란 얼굴 아래로 이름, 제품, 설명, 특징. 무슨 제품인지가 먼저 읽히고 특징은 맨 아래에 작게 둔다."""
    words = "|".join(c["keywords"] + [c["product"], c["tag"]] + [w for w in c["english"].split() if len(w) > 3 and w != "Center"])
    badge = {"soon": "준비 중", "private": "비공개", "preview": "시험판"}.get(state(c))
    badge = badge and t(badge)
    return f"""<li><a class="card c-{c["id"]}" href="{c["code"].lower()}/" data-find="{e(words)}" data-name="{e(c["name"])}" data-code="{c["code"]}" data-product="{e(c["product"])}" data-line="{e(c["line"])}" data-face="{UP}img/face/{c["id"]}.webp">
{round_face(UP, c)}<h3>{e(c["name"])}</h3>
<span class="product">{c["code"]} {e(c["product"])}</span>
<span class="text">{e(c["line"])}</span>
<span class="trait">{e(c["trait"])}</span>{f'<span class="badge">{badge}</span>' if badge else ""}</a></li>"""


def mate(root, base, c):
    return f'<li><a class="mate c-{c["id"]}" href="{base}{c["code"].lower()}/">{round_face(root, c)}<span><b>{e(c["name"])}</b><span class="product">{c["code"]} {e(c["product"])}</span></span></a></li>'


def making():
    """우리는 이렇게 만듭니다: 그림 두 장과 한두 줄"""
    who = {i: (i, ID[i]["color"]) for i in ("aegis", "prism", "scout", "noah", "snap")}
    ring = [who[i] for i in ("aegis", "prism", "scout", "noah")]
    link = {c["id"]: repo(c) for c in OTHERS}
    return f"""<section class="making" id="making"><div class="wrap"><h2>{t("우리는 이렇게 만듭니다")}</h2>
<figure>{pictures.ring_wide(ring)}{pictures.ring_tall(ring)}
<figcaption>{t('HKC는 배운 것을 모아 두는 지식 센터이고 공개하지 않습니다. HSF는 제품들이 함께 쓰는 화면 디자인입니다. <a href="{link}">HSF 보기</a>').format(link=link["hsf"])}</figcaption></figure>
<h3>{t("기록 세 가지가 없으면 <span>새 버전이 나가지 못합니다</span>")}</h3>
<figure>{pictures.gate_wide(who["snap"])}{pictures.gate_tall(who["snap"])}
<figcaption>{t('서두르면 빼먹기 쉬워서, 올리는 순간에 발행 문이 확인합니다. 누구나 자기 저장소에 달 수 있습니다. <a href="{link}">발행 문 세트 보기</a>').format(link=link["kit"])}</figcaption></figure>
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
<p class="from">{t('{name}({code})의 <a href="{link}">공개 문서</a>에서 골라 새로 풀어 쓴 글입니다.').format(name=e(c["name"]), code=c["code"], link=repo(c, p["src"]))}</p>
<div class="near-pages" role="group" aria-label="{t("이어진 쪽")}">{"".join(f'<button type="button" data-page="{n}">{e(title[n])}</button>' for n in near)}</div></article>"""
    return f"""<dialog id="wiki" aria-labelledby="wiki-t"><div>
<header><div><h2 id="wiki-t">{t("네오가 읽는 지식 위키")}</h2><p class="lead">{t("점 하나가 배운 것 하나입니다. 눌러서 이어진 쪽을 따라가 보세요. 공개 문서에서 고른 예시입니다.")}</p></div><button type="button" data-close>{t("닫기")}</button></header>
<svg class="net" viewBox="0 0 960 350" aria-hidden="true">{lines}{dots}</svg>
{articles}
<p class="dlinks"><a class="btn" href="hkc/">{t("네오가 맡은 지식 센터 소개")}</a></p>
</div></dialog>"""


def home():
    spots = "".join(f'<a class="spot s-{i}" href="{ID[i]["code"].lower()}/" data-cat="{i}" data-name="{e(ID[i]["name"])}" data-product="{e(ID[i]["product"])}" data-line="{e(ID[i]["line"])}" data-face="{UP}img/face/{i}.webp"><span class="sr">{e(ID[i]["name"])}, {e(ID[i]["product"])}</span></a>' for i in CAST)
    rooms = ""
    for r in DATA["rooms"]:
        mine = [card(c) for c in CATS if c["room"] == r["id"]]
        # 여섯 마리는 네 장씩 놓으면 두 자리가 비어서 세 장씩 놓는다
        rooms += f"""<section class="room{" wide" if len(mine) == 6 else ""}"><header><h2>{e(r["name"])}</h2><p>{e(r["about"])}</p></header><ul>{"".join(mine)}</ul></section>"""
    body = f"""<a class="skip" href="#cats">{t("냥이 카드로 바로 가기")}</a>
<div class="hero">
{top(UP)}
<main class="floor">
<div class="say"><h1>{e(SITE["heading"])}</h1><p>{e(SITE["lead"])}</p></div>
<div class="find" id="find" role="search">
<div class="box"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>
<input id="q" type="search" autocomplete="off" spellcheck="false" enterkeyhint="go" placeholder="{t("무엇을 하고 싶나요?")}" aria-label="{t("냥이 찾기")}" aria-controls="found"><button type="button" id="clear" hidden>{t("지우기")}</button></div>
<div class="words" role="group" aria-label="{t("찾기 예시")}">{"".join(f'<button type="button">{e(w)}</button>' for w in SITE["examples"])}</div>
<div class="found" id="found" hidden></div><p class="sr" id="count" role="status"></p>
</div>
<div class="stage" id="stage"><div class="world" id="world">
<picture><source media="(min-width: 1100px) and (min-resolution: 1.5dppx), (min-width: 2100px)" srcset="{UP}office/base-3952.webp"><img id="picture" src="{UP}office/base-2400.webp" width="3952" height="1880" fetchpriority="high" alt="{t("고양이들이 함께 일하는 넓은 사무실. 가운데 위에서 아르콘이 지휘봉을 들고, 오른쪽 서재에서 별 모자를 쓴 네오가 커다란 책 위에 앉아 있다. 앞쪽의 작은 방에서는 파인더가 서류를 들고 있다")}"></picture>
<canvas id="moving" aria-hidden="true"></canvas>{spots}</div>
<div class="tip" id="tip" role="status" hidden><b></b><i></i><p></p><small>{t("한 번 더 누르면 열려요")}</small></div>
<button type="button" class="enlarge" id="enlarge" aria-haspopup="dialog" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/></svg>{t("크게 보기")}</button></div>
<div class="now"><p class="line" id="line">{t("아르콘이 일을 나누고, 네오가 지식을 건네요")}</p>
<p class="hint"><span>{t("예시로 움직이는 화면")}</span><span class="order">{t("아르콘의 지시")}</span><span class="know">{t("네오의 지식")}</span></p>
<button type="button" class="pause" id="pause"><span>{t("멈추기")}</span></button></div>
</main></div>
<div class="plan" id="cats"><div class="wrap">{rooms}</div></div>
{making()}
<dialog id="big" aria-label="{t("사무실 크게 보기")}"><button type="button" class="shut" data-close>{t("닫기")}</button>
<div class="pan" id="pan"><div class="field" id="field"></div></div><p class="swipe" id="swipe">{t("손가락으로 밀어서 구경하세요")}</p></dialog>
<dialog id="board" aria-labelledby="board-t"><div>
<header><div><h2 id="board-t">{t("아르콘의 지휘판")}</h2><p class="lead">{t("지금 누가 무슨 일을 하는지 보여 주는 예시입니다. 실제 작업 기록이 아닙니다.")}</p></div><button type="button" data-close>{t("닫기")}</button></header>
<ul id="jobs"></ul><p id="nojobs">{t("아직 맡은 일이 없어요. 화면이 움직이기 시작하면 여기에 나타나요.")}</p>
<template id="job"><li><img src="{UP}img/paw.png" alt="" width="58" height="58"><div><b></b><q></q></div><span></span></li></template>
<p class="dlinks"><a class="btn plain" href="mao/">{t("아르콘이 맡은 프로그램 보기")}</a></p>
</div></dialog>
{wiki()}
{bottom(UP)}"""
    return page("", t("HackNyang, 서버와 보안을 맡은 고양이들"), body, root=UP, cls="home", desc=SITE["description"], css=("spots.css",), js=(f"js/words/{LANG}.js", "js/find.js", "office/stage.js"),
                preload=f'<link rel="modulepreload" href="{UP}office/paint.js">')


# ── 제품 ──
def aside(key, tag="p"):
    """한국어가 아닌 쪽에만 덧붙이는 안내: 이어지는 문서나 화면이 어느 언어라는 것"""
    return "" if LANG == "ko" or (key, LANG) == ("english", "en") else f'<p class="korean">{remark(key)}</p>' if tag == "p" else f' <span class="korean">({remark(key)})</span>'


def packages(c, release):
    """릴리스의 실행 파일과 소스 묶음, 검산 파일을 안내한다. 내려받기는 공식 발행 페이지에서 한다."""
    names = [x["name"] for x in release["files"]
             if (x["name"].endswith((".apk", ".exe", ".zip", ".tar.gz", ".html"))
                 or (c["code"] in {"DRC", "SCC", "WFC", "FFC", "PBC"} and x["name"].startswith("SHA256SUMS"))
                 or (c["code"] in {"LAC", "DAC", "SOC", "DBOC", "FAC", "ATC"} and x["name"].endswith(("SHA256SUMS", ".sha256"))))
             and not x["name"].endswith("-engine-sources.zip") and not x["name"].startswith("ffmpeg-")]
    files = "".join(f"<li>{e(name)}</li>" for name in names)
    if not release["files"]:
        files = "<li>Source code (zip / tar.gz)</li>"

    return f'<ul>{files}</ul>' if files else ""


def product(c):
    root, r, lower = UP + "../", release(c), c["code"].lower()
    downloads = []
    if r:
        downloads = [("", r)]
        if c["code"] == "DRC":
            downloads = [("Linux ", r), ("Windows ", r["windows"])]
    buttons, english = "", None if LANG == "ko" else EN["readme"].get(c["code"])  # english: 영어 README에서 설치를 설명하는 자리
    if c.get("repo"):
        for platform, release_info in downloads:
            buttons += f'<a class="btn main" href="{e(release_info["url"])}">{platform}{t("GitHub에서 시험판 받기" if r.get("preview") else "GitHub에서 받기")}</a>'
        buttons += f'<a class="btn{"" if r else " main"}" href="{repo(c, "README.en.md" if english else "")}">{t("GitHub에서 보기")}</a>'
    note = {"private": "비공개로 만드는 중이라 소개만 합니다", "soon": '<span class="chip">준비 중</span> 아직 받을 수 있는 버전이 없습니다'}.get(state(c))
    versions = " · ".join(platform + e(item["version"]) for platform, item in downloads)
    note = t(note) if note else t({"preview": "공개 시험판 {v}, 정식 버전은 아직 없습니다", "early": "최신 버전 {v}, 초기 버전입니다"}.get(state(c), "최신 버전 {v}")).format(v=versions)
    seat = img(root, f"img/seat/{c['id']}.webp", t("사무실에서 본 {name}의 자리").format(name=c["name"]), lazy=False, cls="seat")
    shots = ""
    for i, s in enumerate(c.get("shots", []), 1):
        path = f"img/shot/{lower}-{i}.webp"
        w, h = size(SRC / path)
        shots += f'<li{" class=tall" if h > w else ""}><figure><a href="{root}{path}">{img(root, path, s["alt"])}</a><figcaption>{e(s["cap"])}</figcaption></figure></li>'
    done, nxt = ("".join(f"<li>{e(x)}</li>" for x in c.get(k, [])) for k in ("done", "next"))
    parts = [
        f'<p class="who">{e(c["who"])} {e(c["start"])}</p>',
        f'<section><h2>{t("만들고 있는 일" if state(c) == "soon" else "하는 일")}</h2><ul class="tasks">{"".join(duty(*x) for x in c["tasks"])}</ul></section>',
        f'<section class="notes"><h2>{t("알아 두세요")}</h2><ul>{"".join(f"<li>{e(n)}</li>" for n in c["notes"])}</ul></section>',
        f'<section><h2>{t("화면")}</h2>{aside("shots")}{f'<p class="korean">{e(c["shotsNote"])}</p>' if c.get("shotsNote") else ""}<ul class="shots">{shots}</ul></section>' if shots else "",
        f'<section><h2>{t("쓰는 모습")}</h2><video controls preload="none" src="{root}{e(c["video"])}"></video></section>' if c.get("video") else "",
        f'<section><h2>{t("로드맵")}</h2><div class="road"><div class="done"><h3>{t("된 것")}</h3><ul>{done}</ul></div><div><h3>{t("다음에 할 것")}</h3><ul>{nxt}</ul></div></div><p class="more"><a href="{repo(c, c["roadmap"])}">{t("저장소에서 자세히 보기")}</a>{aside("korean", "span")}</p></section>' if done else "",
        f'<section><h2>{t("이렇게 만들었어요")}</h2>{aside("docs")}<ul class="links">{"".join(f"<li><a href={chr(34)}{repo(c, p)}{chr(34)}>{e(n)}</a></li>" for n, p in c["made"])}</ul></section>' if c.get("made") else "",
    ]
    side = ""
    if c.get("env"):
        env = (DEEP.get(c["code"].lower(), {}).get("env") if LANG == "ko" else None) or c["env"] + ([[remark("screens"), remark(EN["screens"][c["code"]])]] if LANG != "ko" and c["code"] in EN["screens"] else [])
        side += f'<section><h2>{t("필요한 환경")}</h2><dl>{"".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in env)}</dl></section>'
    if c["status"] == "private":
        side += f"<section><h2>{t('받는 방법')}</h2><p>{t('공개하지 않은 제품이라 받을 수 없습니다.')}</p></section>"
    elif not r:
        side += f"<section><h2>{t('받는 방법')}</h2><p>{t('아직 받을 수 있는 버전이 없습니다. 나오면 이 자리에서 알려 드리겠습니다.')}</p></section>"
    else:
        how = f'<p><a href="{repo(c, f"README.en.md#{english}" if english else "README.md#" + c["install"])}">{t("설치하는 순서 보기")}</a>{aside("english" if english else "korean", "span")}</p>' if c.get("install") else ""
        side += f'<section><h2>{t("받는 방법")}</h2><p>{t("GitHub의 릴리스 페이지에서 받습니다.")}</p>'
        for platform, item in downloads:
            label = t("{v} 받으러 가기").format(v=platform + e(item["version"]))
            side += f'<p><a href="{e(item["url"])}">{label}</a></p>{packages(c, item)}'
            if platform:
                guide = "docs/windows/README.md" if platform.startswith("Windows") else "README.md"
                url = f'{repo(c)}/blob/{e(item["version"])}/{guide}'
                side += f'<p><a href="{url}">{platform}{t("설치하는 순서 보기")}</a>{aside("korean", "span")}</p>'
        side += ("" if len(downloads) > 1 else how) + "</section>"
    deep = DEEP.get(lower) if LANG == "ko" else None
    jump, main_, last = deep_page(c, deep) if deep else ("", "".join(parts), "")
    room = next(x for x in DATA["rooms"] if x["id"] == c["room"])
    mates = "".join(mate(root, "../", m) for m in CATS if m["room"] == c["room"] and m is not c)
    body = f"""<a class="skip" href="#main">{t("본문으로 바로 가기")}</a>
{top(root, "../", path=f"{lower}/")}
<main id="main">
<div class="head c-{c["id"]}"><div class="wrap">{round_face(root, c, t("{name}의 얼굴").format(name=c["name"]), lazy=False)}
<div><h1>{e(c["name"])}</h1><p class="product">{c["code"]} {e(c["product"])}{"" if LANG == "en" else f' <span lang="en">{e(c["english"])}</span>'}</p>
<p class="line">{e(c["line"])}</p>
<p class="go">{buttons}<span class="ver">{note}</span></p></div>
{seat}</div></div>
{jump}
<div class="wrap cols c-{c["id"]}{" long" if deep else ""}"><div>{main_}</div><aside aria-label="{t("{name} 받기와 환경").format(name=e(c["name"]))}">{side}</aside></div>
{last}
<section class="mates"><div class="wrap"><h2>{t("{room}의 다른 냥이").format(room=e(room["name"]))}</h2><ul>{mates}</ul></div></section>
</main>
{bottom(root, f"{lower}/")}"""
    return page(f"{lower}/", f"{c['name']} {c['code']}, {c['product']} | HackNyang", body, root=root, cls="sheet", desc=c["line"])


def about():
    a, root = SITE["about"], UP + "../"

    def chip(code):
        c = BY[code]
        return f'<a href="../{code.lower()}/">{img(root, f"img/face/{c["id"]}.webp")}{e(c["name"])} {code}</a>'

    parts = [
        f'<section class="wrap"><h2>{t("세 가지 약속")}</h2><ul class="promise">{"".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>" for t, p in a["promises"])}</ul></section>',
        f'<section class="wrap"><h2>{t("무엇부터 볼까요?")}</h2><ul class="paths">{"".join(f"<li><h3>{e(t)}</h3><div>{''.join(map(chip, codes))}</div></li>" for t, codes in a["paths"])}</ul></section>',
        f'<section class="wrap"><h2>{t("만든 사람")}</h2>{"".join(f"<p>{e(p)}</p>" for p in a["story"])}</section>' if a["story"] else "",
        f'<section class="wrap"><h2>{t("강의")}</h2><ul class="promise">{"".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>" for t, p in a["lectures"])}</ul></section>' if a["lectures"] else "",
        f'<section class="wrap"><h2>{t("연락하기")}</h2><p>{e(a["contact"])}</p></section>' if a["contact"] else "",
    ]
    body = f"""<a class="skip" href="#main">{t("본문으로 바로 가기")}</a>
{top(root, "../", "about", "about/")}
<main id="main">
<div class="intro"><div class="wrap"><div><h1>{t("왜 고양이가 서버를 지키나요?")}</h1>{"".join(f"<p>{e(p)}</p>" for p in a["why"])}</div>
<img src="{root}img/share.jpg" alt="{t("고양이들이 일하는 사무실")}" width="1200" height="630"></div></div>
{"".join(parts)}</main>
{bottom(root, "about/")}"""
    return page("about/", t("HackNyang 소개"), body, root=root, cls="about sheet", desc=t("HackNyang의 프로그램을 왜 만들었고, 무엇을 약속하며, 어떤 냥이부터 보면 좋은지 소개합니다."))


def lost():
    body = f"""{top("/", "/")}<main class="lost">{img("/", "img/seat/trace.webp", "보라색 의자에 앉아 휴대폰을 들여다보는 트레이스", lazy=False)}<h1>이 자리에는 냥이가 없어요</h1><p>주소가 바뀌었거나 잘못 적혔습니다.</p><p lang="en">No cat lives at this address. Pick a language below, or go back to the office.</p><p><a class="btn" href="/">사무실로 돌아가기</a></p></main>{bottom("/")}"""
    return page("404.html", "찾을 수 없는 페이지 | HackNyang", body, root="/", cls="sheet", index=False)


# ── 자세한 소개 ── content/deep/<코드>.json이 있는 제품은 숫자, 기능, 로드맵 전문, 패치, 검증, 보안 점검까지 보여 준다
def marks(c, text, base):
    """저장소의 글 한 줄: 굵게, 코드, 링크. 저장소 안의 링크는 GitHub의 그 글로 보낸다."""
    def link(m):
        to = m[2]
        if not to.startswith("http"):
            file, _, anchor = to.partition("#")
            path = posixpath.normpath(posixpath.join(posixpath.dirname(base), file)) if file else base
            to = repo(c, path) + (f"#{anchor}" if anchor else "")
        return f'<a href="{to}">{m[1]}</a>'
    keep = []
    text = re.sub(r"`([^`]+)`", lambda m: keep.append(f"<code>{e(m[1])}</code>") or f"\0{len(keep) - 1}\0", text)
    text = re.sub(r"\[((?:[^\[\]])+)\]\(([^)\s]+)\)", link, e(text))
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"^\[([ x])\] ", lambda m: f'<span class="tick{" done" if m[1] == "x" else ""}" role="img" aria-label="{"끝남" if m[1] == "x" else "아직"}"></span>', text)
    return re.sub("\0(\\d+)\0", lambda m: keep[int(m[1])], text)


def document(c, text, base):
    """저장소의 마크다운을 그대로 옮긴다. 제목, 문단, 표, 목록(한 단 더 들어간 것까지), 인용, 명령만 안다. 모르는 것이 나오면 멈춘다."""
    text = re.sub(r"</?sub>", "", text)
    say, out = (lambda x: marks(c, x, base)), []
    lines, i = re.sub(r"<!--.*?-->", "", text, flags=re.S).strip().split("\n"), 0
    item = r"(\s*)(?:([-*])|\d+\.) (.+)"

    def items(rows):
        """[(들여쓰기, 점인가, 글)]을 목록으로. 더 들어간 줄은 바로 앞 줄의 아래 목록이 된다."""
        html, k, tag = "", 0, "ul" if rows[0][1] else "ol"
        while k < len(rows):
            j = k + 1
            while j < len(rows) and rows[j][0] > rows[0][0]:
                j += 1
            html += f"<li>{say(rows[k][2])}{items(rows[k + 1:j]) if j > k + 1 else ''}</li>"
            k = j
        return f"<{tag}>{html}</{tag}>"

    while i < len(lines):
        x = lines[i]
        if not x.strip() or re.fullmatch(r"-{3,}", x.strip()):
            i += 1
        elif m := re.fullmatch(r"(#+) (.+)", x):
            out += [] if len(m[1]) == 1 else [f"<h{len(m[1]) + 1}>{say(m[2])}</h{len(m[1]) + 1}>"]
            i += 1
        elif x.startswith("```"):
            j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith("```"))
            out.append(f"<pre tabindex=0>{e(chr(10).join(lines[i + 1:j]))}</pre>")
            i = j + 1
        elif x.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            head, _, *rows = [[y.strip().replace("\0", "|") for y in line.strip().replace("\\|", "\0").strip("|").split("|")] for line in lines[i:j]]
            out.append(sheet([say(y) for y in head], [[say(y) for y in r] for r in rows]))
            i = j
        elif x.startswith(">"):
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            out.append(f"<blockquote><p>{say(' '.join(y[1:].strip() for y in lines[i:j]))}</p></blockquote>")
            i = j
        elif re.fullmatch(item, x):
            rows = []
            while i < len(lines) and lines[i].strip():
                if m := re.fullmatch(item, lines[i]):
                    rows.append([len(m[1]), bool(m[2]), m[3]])
                elif lines[i][0] == " ":
                    rows[-1][2] += " " + lines[i].strip()
                else:
                    break
                i += 1
                if i + 1 < len(lines) and not lines[i].strip() and re.fullmatch(item, lines[i + 1]):  # 줄을 띄운 목록
                    i += 1
            out.append(items(rows))
        elif re.match(r"[<!`]", x):
            sys.exit(f"{base}에 옮길 줄 모르는 모양이 있습니다: {x[:60]}")
        else:
            j = i
            while j < len(lines) and lines[j].strip() and not re.match(r"[#|>]|```|<|(-|\d+\.) ", lines[j]):
                j += 1
            out.append(f"<p>{say(' '.join(lines[i:max(j, i + 1)]))}</p>")
            i = max(j, i + 1)
    return "".join(out)


def sheet(head, rows):
    """좁은 화면에서는 한 줄이 한 묶음으로 접히는 표"""
    plain = lambda h: re.sub("<[^>]+>", "", h)
    return (f'<table class="sheet-table"><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in head)}</tr></thead><tbody>'
            + "".join("<tr>" + "".join(f'<td data-th="{plain(h)}">{x}</td>' for h, x in zip(head, r)) + "</tr>" for r in rows) + "</tbody></table>")


def bar(part):
    """길이가 값인 막대. 왼쪽 끝은 각지고 값이 끝나는 쪽만 둥글다."""
    return f'<svg class="bar" height="16" aria-hidden="true"><rect width="{part:.4g}%" height="16" rx="4"/><rect width="4" height="16"/></svg>'


def proof(c, d):
    """잰 값. 맨 아래 막대가 지금이고, 그 위는 앞 버전이나 견준 것이다. same이면 모두 지금 값이다. 값이 하나면 막대 없이 숫자만 쓴다."""
    p = d["proof"]
    rows = lambda b: "".join(f'<li{"" if i or b.get("same") else " class=old"}><span>{e(v)}</span>{bar(n / b["max"] * 100)}<b>{e(label)}</b></li>' for i, (v, n, label) in enumerate(b["rows"]))
    figures = "".join(f"<div><dt>{e(b)}</dt><dd>{e(a)}</dd></div>" for a, b in p.get("figures", []))
    return f"""<section class="proof c-{c["id"]}" id="proof"><div class="wrap"><div><h2>{e(p["title"])}</h2>{"".join(f"<p>{e(x)}</p>" for x in p["text"])}
<p class="small">{e(p["note"])}</p>{f'<p><a href="{repo(c, p["link"][1])}">{e(p["link"][0])}</a></p>' if p.get("link") else ""}</div>
<div>{"".join(f'<h3>{e(b["title"])}</h3><ul class="bars">{rows(b)}</ul>' for b in p.get("bars", []))}{f'<dl class="figures">{figures}</dl>' if figures else ""}</div></div></section>"""


def deep_page(c, d):
    """자세한 소개: 하는 일, 기능, 화면, 로드맵, 패치, 검증, 보안 점검, 채점 결과의 차례. 자료에 없는 칸은 나오지 않는다."""
    root = "../"
    more = lambda x: f'<p class="more"><a href="{repo(c, x["link"][1])}">{e(x["link"][0])}</a></p>' if x.get("link") else ""
    lead = lambda x: f'<p class="lead">{e(x)}</p>' if x else ""
    small = lambda x: f'<p class="small">{e(x)}</p>' if x else ""
    grid = lambda x: sheet([e(y) for y in x["head"]], [[e(y) for y in r] for r in x["rows"]]) if x.get("rows") else ""
    pairs = lambda rows: "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in rows)
    parts = [("work", "만들고 있는 일" if state(c) == "soon" else "하는 일", f'<p class="who">{e(c["who"])} {e(c["start"])}</p><ul class="tasks duties">{"".join(duty(*x) for x in d["duties"])}</ul>'),
             ("features", "기능", "".join(f'<div class="feats"><h3>{e(g)}</h3><dl>{pairs(items)}</dl></div>' for g, items in d["features"]) + small(d.get("engines")))]
    for x in d.get("extra", []):  # 저장소를 공개하지 않는 네오처럼, 다른 냥이에게 없는 칸
        rows = sheet([e(y) for y in x["head"]], [[e(y) for y in r[:-1]] + [f'<a href="{e(r[-1][1])}">{e(r[-1][0])}</a>'] for r in x["rows"]]) if x.get("rows") else ""
        parts.append((x["id"], x["title"], lead(x.get("lead")) + (f'<dl class="how">{pairs(x["list"])}</dl>' if x.get("list") else "") + rows + small(x.get("note")) + more(x)))
    if d.get("shots"):
        shots = ""
        for s in d["shots"]:
            code = c["code"].lower()
            # 여러 언어에서 쓰는 화면은 공통 목록의 그림을 그대로 쓴다.
            path = f"img/shot/{code}-{s['shared']}.webp" if "shared" in s else f"img/shot/{code}/{s['file']}.webp"
            w, h = size(SRC / path)
            shots += f'<li{" class=wide" if s.get("wide") else " class=tall" if h > w else ""}><figure><a href="{root}{path}">{img(root, path, s["alt"])}</a><figcaption>{e(s["cap"])}</figcaption></figure></li>'
        phones = " phones" if shots.count("<li") == shots.count("<li class=tall") else ""
        parts.append(("screens", "화면", f'{lead(d.get("shotsNote"))}<ul class="shots deep{phones}">{shots}</ul>'))
    if r := d.get("roadmap"):
        paper = "".join(document(c, (ROOT / "data/roadmap" / x["file"]).read_text("utf-8"), x["from"].partition("#")[0]) for x in [r, *r.get("more", [])])
        parts.append(("roadmap", "로드맵", f'<p class="lead">{e(r["note"])} <a href="{repo(c, r["from"])}">저장소에서 보기</a></p><div class="paper">{paper}</div>'))
    if p := d.get("patches"):
        most = max([r[4] or 0 for r in p["rows"]])
        count = lambda n: f"{bar(n / most * 100)}<span>시험 {n:,}개</span>" if n else ""
        parts.append(("patches", "패치", f'{lead(p.get("note"))}<ol class="patches{"" if most else " short"}">{"".join(f"<li><div><b>{e(v)}</b><span>{e(when)}</span></div><div><h3>{e(name)}</h3><p>{e(what)}</p></div>{f"<div>{count(n)}</div>" if most else ""}</li>" for v, when, name, what, n in p["rows"])}</ol>{more(p)}'))
    if x := d.get("checks"):
        review = x.get("review", {})
        scope = lead(f'{review["version"]} · {review["summary"]}') if review.get("version") and review.get("summary") else ""
        if windows := review.get("windows"):
            scope += lead(f'Windows {windows["version"]} · {windows["summary"]}')
        scope += lead(review.get("performance")) + lead(review.get("setup"))
        parts.append(("checks", "검증", scope + lead(x.get("lead")) + (grid(x["table"]) + small(x["table"].get("note")) if x.get("table") else "") + (f'<dl class="how">{pairs(x["list"])}</dl>' if x.get("list") else "") + more(x)))
    if x := d.get("security"):
        story = f'<div class="story"><h3>{e(x["story"]["title"])}</h3>{"".join(f"<p>{e(y)}</p>" for y in x["story"]["text"])}</div>' if x.get("story") else ""
        parts.append(("security", "보안 점검", lead(x["lead"]) + story + grid(x) + more(x)))
    ends = ([("proof", d["proof"].get("nav", "채점 결과"))] if d.get("proof") else []) + ([("made", "이렇게 만들었어요")] if d.get("made") else [])
    nav = "".join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in [p[:2] for p in parts] + ends)
    made = f'<section id="made"><h2>이렇게 만들었어요</h2><ul class="links">{"".join(f"<li><a href={chr(34)}{repo(c, p)}{chr(34)}>{e(n)}</a></li>" for n, p in d["made"])}</ul></section>' if d.get("made") else ""
    untested = f'<section class="untested"><h2>아직 시험하지 못한 것</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in d["untested"])}</ul></section>' if d.get("untested") else ""
    last = (proof(c, d) if d.get("proof") else "") + (f'\n<div class="wrap cols end">{made}{untested}</div>' if made or untested else "")
    return f'<nav class="jump" aria-label="이 쪽의 차례"><ul class="wrap">{nav}</ul></nav>', "".join(f'<section id="{i}"><h2>{e(n)}</h2>{x}</section>' for i, n, x in parts), last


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


def talk():
    """움직이는 사무실이 쓰는 글"""
    return {"names": {i: ID[i]["name"] for i in CAST}, "jobs": OFFICE, "pages": [{k: p.get(k) for k in ("id", "title", "at", "links", "start")} for p in WIKI]}


def words_js():
    """src/js/words/<언어>.js에 냥이 이름과 일의 내용을 덧붙인다. 페이지는 제 언어의 파일 하나만 받는다."""
    return (SRC / f"js/words/{LANG}.js").read_text("utf-8") + f"\n// 여기부터는 tools/build.py가 content/에서 가져온 글이다\nObject.assign(TALK, {json.dumps(talk(), ensure_ascii=False)});\n"


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(SRC, OUT, ignore=shutil.ignore_patterns("glyphs.json"))
    (OUT / "data").mkdir()
    shutil.copy(ROOT / "data/releases.json", OUT / "data/releases.json")
    files, wrong = {}, []
    for lang in reversed(TONGUES):  # 한국어가 마지막이라, 아래의 404와 CSS는 한국어로 만든다
        USED.clear(), MISSING.clear()
        speak(lang)
        pages = {"index.html": home(), "about/index.html": about()} | {f"{c['code'].lower()}/index.html": product(c) for c in CATS}
        files |= {folder(lang) + name: text for name, text in pages.items()} | {f"js/words/{lang}.js": words_js()}
        spare = TEXTS[lang]["text"].keys() - USED if lang != "ko" else set()
        wrong += [f"- {lang} 글이 없음: {x}" for x in sorted(MISSING)] + [f"- {lang} 이제 쓰지 않음: {x}" for x in sorted(spare)]
    if wrong:
        sys.exit("content/의 언어 파일을 고쳐 주세요.\n" + "\n".join(wrong))
    files |= {"404.html": lost(), "css/cats.css": cats_css(), "css/spots.css": spots_css(),
             "css/noscript.css": ".find, .now, #moving { display: none; }\n", ".nojekyll": "", "robots.txt": f"User-agent: *\nAllow: /\nSitemap: {HOME}/sitemap.xml\n"}
    urls = "".join(f"<url><loc>{HOME}/{up}{p}</loc></url>" for up in map(folder, TONGUES) for p in ["", "about/"] + [f"{c['code'].lower()}/" for c in CATS])
    files["sitemap.xml"] = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'
    for name, text in files.items():
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(text, "utf-8", newline="\n")
    print(f"페이지 {sum(n.endswith('.html') for n in files)}장을 _site에 만들었습니다")


if __name__ == "__main__":
    main()
