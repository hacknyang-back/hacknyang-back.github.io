"""글꼴 파일마다 어떤 글자가 들어가야 하는지 센다. tools/fonts.py가 줄일 때, tools/check.py가 빠진 글자를 찾을 때 함께 쓴다.

body      모든 언어의 본문 가운데 한글, 로마자, 부호. 언어 단추의 "Русский"도 여기에 있다
body-ru   러시아어 본문의 키릴 글자
jua       한국어, 영어, 인도네시아어의 제목
mark      맨 위의 상표. 둥근 글꼴이 다른 일본어, 러시아어, 스페인어에서도 같은 모양으로 보인다
round     러시아어와 스페인어의 제목, 일본어 제목 속의 로마자
round-ja  일본어 제목의 가나와 한자. 일본어 본문은 그 컴퓨터에 있는 글꼴로 보인다
"""
from html.parser import HTMLParser
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "_site"
ASCII, MARKS = set(map(chr, range(32, 127))), set("‘’“”…·×가나다라마바사아자차카타파하년월일")
JAPANESE = lambda c: "\u3000" <= c <= "\u30ff" or "\u3400" <= c <= "\u9fff" or "\uff00" <= c <= "\uffef"
CYRILLIC = lambda c: "\u0400" <= c <= "\u052f"
RUSSIAN = set("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя")


class Heads(HTMLParser):
    """둥근 글꼴로 보이는 글: 제목, 굵은 이름, 한 줄 설명, 그림 속의 큰 글"""

    def __init__(self):
        super().__init__()
        self.deep, self.text = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.text |= set(a.get("data-name") or "")
        if self.deep or tag in ("h1", "h2", "h3", "b") or a.get("id") == "line" or tag == "text" and "font-family" in a:
            self.deep += [] if tag in ("img", "br", "input", "path", "circle", "rect") else [tag]

    def handle_endtag(self, tag):
        if self.deep and self.deep[-1] == tag:
            self.deep.pop()

    def handle_data(self, data):
        if self.deep:
            self.text |= set(data)


def heads(lang):
    h = Heads()
    for p in (OUT / lang).rglob("*.html"):
        h.feed(p.read_text("utf-8"))
        h.deep.clear()
    return h.text | set((OUT / f"js/words/{lang}.js").read_text("utf-8").split("\n", 2)[2])  # 사무실의 말풍선과 한 줄 설명. 앞의 두 줄은 설명과 import다


def wanted():
    every = {c for p in OUT.rglob("*") if p.suffix in {".html", ".js", ".json"} for c in p.read_text("utf-8") if c >= " "}
    plain = {c for c in every if not JAPANESE(c) and not CYRILLIC(c)} | ASCII | MARKS
    ours = {c for p in OUT.rglob("*.html") if p.relative_to(OUT).parts[0] not in ("ja", "ru", "es") for c in p.read_text("utf-8")} | set("".join((OUT / f"js/words/{x}.js").read_text("utf-8") for x in ("ko", "en", "id")))
    tall = heads("ja") | heads("ru") | heads("es")
    return {
        "body": plain | set("Русский"),
        "body-ru": {c for c in every if CYRILLIC(c)} | RUSSIAN,
        "jua": ours & plain | ASCII | MARKS,
        "mark": set("HackNyang"),
        "round": {c for c in tall if c >= " " and not JAPANESE(c) and not "\uac00" <= c <= "\ud7a3"} | ASCII | RUSSIAN,
        "round-ja": {c for c in tall if JAPANESE(c)},
    }
