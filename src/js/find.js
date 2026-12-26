// 냥이 찾기. 자료는 이미 화면에 있는 카드에서 읽는다. 밖에 묻지 않고, 친 말도 남기지 않는다.
import { LANG, WORDS } from "./words.js";

const input = document.querySelector("#q"), found = document.querySelector("#found"), clear = document.querySelector("#clear"), say = document.querySelector("#count");
const plain = (s) => s.toLowerCase().replace(/[\s·/.,-]+/g, "");
const FIRST = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ", MIDDLE = "ㅏ ㅐ ㅑ ㅒ ㅓ ㅔ ㅕ ㅖ ㅗ ㅗㅏ ㅗㅐ ㅗㅣ ㅛ ㅜ ㅜㅓ ㅜㅔ ㅜㅣ ㅠ ㅡ ㅡㅣ ㅣ".split(" "), LAST = " ㄱ ㄲ ㄱㅅ ㄴ ㄴㅈ ㄴㅎ ㄷ ㄹ ㄹㄱ ㄹㅁ ㄹㅂ ㄹㅅ ㄹㅌ ㄹㅍ ㄹㅎ ㅁ ㅂ ㅂㅅ ㅅ ㅆ ㅇ ㅈ ㅊ ㅋ ㅌ ㅍ ㅎ".split(" ");
/** 한글을 자모로 풀어 '도커'를 치는 중인 '돜'도 찾는다 */
const jamo = (s) => [...plain(s)].map((c) => { const n = c.charCodeAt(0) - 0xac00; return n >= 0 && n < 11172 ? FIRST[Math.floor(n / 588)] + MIDDLE[Math.floor(n % 588 / 28)] + LAST[n % 28] : c; }).join("");
const initials = (s) => [...plain(s)].map((c) => { const n = c.charCodeAt(0) - 0xac00; return n >= 0 && n < 11172 ? FIRST[Math.floor(n / 588)] : c; }).join("");
const cards = [...document.querySelectorAll("[data-find]")].map((a) => ({ a, name: a.dataset.name, code: a.dataset.code, words: a.dataset.find.split("|"), text: jamo(a.dataset.product + a.dataset.line) }));

/** 영어는 단어의 앞부분으로 찾는다. 가운데까지 보면 AI를 찾을 때 container도 나온다 */
const split = (s) => s.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean), SMALL = new Set("a an and are do for from how i in is it me my of on or the to want with".split(" "));
function english(card, q) {
  const ask = split(q), key = ask.filter((w) => !SMALL.has(w)), names = [card.name, card.code, ...card.words], words = names.flatMap(split), text = split(card.a.dataset.product + " " + card.a.dataset.line);
  if (!ask.length) return 0;
  if (names.some((n) => plain(n) === plain(q))) return 5;
  if (names.some((n) => plain(n).startsWith(plain(q)))) return 4;
  const hit = (list) => key.filter((w) => list.some((x) => x.startsWith(w) || x.length > 4 && w.startsWith(x))).length;
  return hit(words) === key.length && key.length ? 3 : hit(words) ? 2 : hit(text) ? 1 : 0;
}
function score(card, q) {
  if (LANG === "en") return english(card, q);
  const j = jamo(q), all = [card.name, card.code, ...card.words];
  if (all.some((w) => plain(w) === plain(q))) return 5;
  if (all.some((w) => jamo(w).startsWith(j))) return 4;
  if (all.some((w) => jamo(w).includes(j))) return 3;
  if (/^[ㄱ-ㅎ]{2,}$/.test(plain(q)) && all.some((w) => initials(w).startsWith(plain(q)))) return 3;
  if (all.some((w) => plain(w).length > 1 && plain(q).includes(plain(w)))) return 2;  // "지운 사진 되살리기"처럼 길게 쳤을 때
  return card.text.includes(j) ? 1 : 0;
}
function search() {
  const q = input.value.trim();
  clear.hidden = !q; found.hidden = !q;
  if (!q) { say.textContent = ""; return; }
  const hits = cards.map((c) => [score(c, q), c]).filter(([s]) => s).sort((a, b) => b[0] - a[0]).filter(([s], _, all) => LANG === "ko" || s > 2 || all[0][0] < 3).map(([, c]) => c);  // 영어는 모두 맞은 냥이가 있으면 일부만 맞은 냥이는 보이지 않는다
  found.replaceChildren(...hits.map(({ a }) => {
    const one = document.createElement("a"), img = document.createElement("img"), box = document.createElement("span"), b = document.createElement("b"), small = document.createElement("small");
    one.href = a.href; img.src = a.dataset.face; img.alt = ""; b.textContent = `${a.dataset.name} ${a.dataset.code}`; small.textContent = a.dataset.line;
    box.append(b, small); one.append(img, box);
    return one;
  }));
  if (!hits.length) { const p = document.createElement("p"); p.textContent = WORDS.none(q); found.append(p); }
  say.textContent = WORDS.count(hits.length);
}
input.addEventListener("input", search);
input.addEventListener("keydown", (e) => {
  if (e.isComposing) return;
  if (e.key === "Enter") { e.preventDefault(); found.querySelector("a")?.click(); }
  if (e.key === "ArrowDown") { e.preventDefault(); found.querySelector("a")?.focus(); }
  if (e.key === "Escape") { input.value = ""; search(); }
});
found.addEventListener("keydown", (e) => {
  const at = document.activeElement;
  if (e.key === "ArrowDown") { e.preventDefault(); at.nextElementSibling?.focus(); }
  if (e.key === "ArrowUp") { e.preventDefault(); (at.previousElementSibling ?? input).focus(); }
  if (e.key === "Escape") { input.value = ""; search(); input.focus(); }
});
clear.addEventListener("click", () => { input.value = ""; search(); input.focus(); });
for (const b of document.querySelectorAll(".words button")) b.addEventListener("click", () => { input.value = b.textContent; search(); input.focus({ preventScroll: true }); });
document.addEventListener("click", (e) => { if (!e.target.closest("#find")) found.hidden = true; });
input.addEventListener("focus", () => { if (input.value.trim()) found.hidden = false; });
if (input.value) search();
