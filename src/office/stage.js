// 첫 화면의 사무실: 그림 위의 링크, 소개 풍선, 멈추기, 지휘판과 위키 창.
import { JOBS, NAMES, PAGES } from "./data.js";
import { W, H, createPaint } from "./paint.js";
import { createStory } from "./story.js";

const $ = (q, from = document) => from.querySelector(q), stage = $("#stage"), world = $("#world"), tip = $("#tip"), line = $("#line"), button = $("#pause");
const spots = [...document.querySelectorAll(".spot")], still = matchMedia("(prefers-reduced-motion: reduce)");
const number = Object.fromEntries(PAGES.map((p, i) => [p.id, i])), pages = PAGES.map((p) => ({ ...p, links: p.links.map((id) => number[id]) }));
let held = null, board = [];

const paint = createPaint({
  canvas: $("#moving"), picture: $("#picture"), base: import.meta.url, names: NAMES, pages,
  known: pages.flatMap((p, i) => p.start ? [i] : []), onFrame: follow,
});
const story = createStory({
  paint, names: NAMES, pages, jobs: JOBS.map((j) => ({ ...j, page: number[j.page] })),
  tell(text) { line.textContent = text; },
  onChange(list) { board = list; if ($("#board").open) fill(); },
});

// ── 그림 위의 링크 ── 자리는 CSS에 적혀 있고, 걷는 냥이만 따라간다
function follow() {
  for (const a of spots) {
    const { r, away } = paint.where(a.dataset.cat);
    if (!away && !a.moved) continue;
    a.moved = away;
    Object.assign(a.style, away ? { left: `${r[0] / W * 100}%`, top: `${r[1] / H * 100}%`, width: `${(r[2] - r[0]) / W * 100}%`, height: `${(r[3] - r[1]) / H * 100}%` } : { left: "", top: "", width: "", height: "" });
  }
  if (held && paint.where(held.dataset.cat).away) place();
}
/** 휴대폰에서는 사무실이 작아서, 소개를 그림 위가 아니라 한 줄 설명 자리에 편다 */
const under = () => getComputedStyle(document.documentElement).getPropertyValue("--under").trim() === "on";
function place() {
  const low = under(), to = low ? line.parentElement : stage;
  if (tip.parentElement !== to) to.append(tip);
  if (low) { tip.style.left = tip.style.top = ""; tip.classList.remove("below"); return; }
  const { r } = paint.where(held.dataset.cat), u = world.clientWidth / W, box = stage.getBoundingClientRect(), at = world.getBoundingClientRect(), half = tip.offsetWidth / 2 + 8;
  const x = at.left - box.left + (r[0] + r[2]) / 2 * u, up = at.top - box.top + r[1] * u - 12, below = up < tip.offsetHeight + 8;
  tip.classList.toggle("below", below);
  tip.style.left = `${Math.min(Math.max(x, half), stage.clientWidth - half)}px`;
  tip.style.top = `${below ? at.top - box.top + r[3] * u + 14 : up}px`;
}
let release = 0;
function hold(a, touch = false) {
  if (a === held) return;
  held = a;
  clearTimeout(release);
  paint.hold(a?.dataset.cat ?? null);
  tip.hidden = !a;
  $("small", tip).hidden = !touch;
  if (!a) return;
  $("b", tip).textContent = a.dataset.name; $("i", tip).textContent = a.dataset.product; $("p", tip).textContent = a.dataset.line;
  place();
}
function go(a) {
  hold(a); paint.hop(a.dataset.cat);
  const dialog = { archon: "#board", neo: "#wiki" }[a.dataset.cat];
  setTimeout(() => { if (dialog) { hold(null); open($(dialog)); } else location.href = a.href; }, paint.moving ? 420 : 0);
}
for (const a of spots) {
  a.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") hold(a); });
  a.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse" && document.activeElement !== a) hold(null); });
  a.addEventListener("focus", () => { if (a.matches(":focus-visible")) hold(a); });
  a.addEventListener("blur", () => { if (held === a) hold(null); });
  a.addEventListener("click", (e) => {
    if (e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault(); go(a);
  });
}

// ── 손가락 ── 한 번은 소개, 한 번 더 누르면 연다. 작은 화면에서는 냥이가 손가락보다 작아서, 누른 곳에서 가장 가까운 냥이를 고른다
let finger = false;
const REACH = 14;  // 냥이의 네모에서 이만큼(화면의 점) 바깥까지 받아 준다
function nearest(x, y) {
  let best = null, least = Infinity;
  for (const a of spots) {
    const r = a.getBoundingClientRect(), far = Math.hypot(x - (r.left + r.right) / 2, y - (r.top + r.bottom) / 2);
    if (x > r.left - REACH && x < r.right + REACH && y > r.top - REACH && y < r.bottom + REACH && far < least) { best = a; least = far; }
  }
  return best;
}
stage.addEventListener("pointerdown", (e) => { finger = e.pointerType !== "mouse"; }, true);
stage.addEventListener("click", (e) => {
  if (!finger || !e.detail || tip.contains(e.target)) return;  // detail이 0이면 키보드로 누른 것이다
  e.preventDefault(); e.stopPropagation();
  const a = nearest(e.clientX, e.clientY);
  if (a && a === held) { go(a); return; }
  hold(a, true);
  release = setTimeout(() => a && held === a && hold(null), 9000);
}, true);
tip.addEventListener("mousedown", (e) => e.preventDefault());  // 누르는 순간 소개가 닫히지 않게 한다
tip.addEventListener("click", () => held && go(held));
addEventListener("pageshow", () => hold(null));

// ── 멈추기 ──
function label(on) { button.setAttribute("aria-pressed", String(!on)); $("span", button).textContent = on ? "멈추기" : "움직이기"; button.classList.toggle("off", !on); }
button.addEventListener("click", () => {
  const on = button.classList.contains("off");
  label(on);
  if (on) { paint.play(true); begin(); } else paint.play(false);
});
let begun = false;
function begin() { if (!begun) { begun = true; story.start(); } }

// ── 지휘판과 위키 ──
function open(dialog) { if (dialog.id === "board") fill(); dialog.showModal(); }
for (const d of document.querySelectorAll("dialog")) d.addEventListener("click", (e) => { if (e.target === d || e.target.closest("[data-close]")) d.close(); });
function fill() {
  const rows = $("#jobs"), one = $("#job");
  rows.replaceChildren(...board.map((job) => {
    const li = one.content.firstElementChild.cloneNode(true), card = $(`.spot[data-cat="${job.cat}"]`);
    li.dataset.cat = job.cat; li.classList.toggle("done", Boolean(job.done));
    $("img", li).src = card.dataset.face; $("b", li).textContent = NAMES[job.cat]; $("q", li).textContent = job.ask; $("span", li).textContent = job.step;
    return li;
  }));
  $("#nojobs").hidden = board.length > 0;
}
const wiki = $("#wiki");
function read(id) {
  for (const a of wiki.querySelectorAll("article")) a.hidden = a.id !== `w-${id}`;
  const near = new Set([id, ...PAGES[number[id]].links, ...PAGES.filter((p) => p.links.includes(id)).map((p) => p.id)]);
  for (const n of wiki.querySelectorAll("[data-page]")) { n.classList.toggle("now", n.dataset.page === id); n.classList.toggle("near", near.has(n.dataset.page)); if (n.tagName === "BUTTON") n.setAttribute("aria-pressed", String(n.dataset.page === id)); }
  for (const l of wiki.querySelectorAll("line")) l.classList.toggle("near", l.dataset.a === id || l.dataset.b === id);
}
wiki.addEventListener("click", (e) => { const n = e.target.closest("[data-page]"); if (n) { read(n.dataset.page); $(`#w-${n.dataset.page} h3`).focus({ preventScroll: true }); } });
read("unknown");

paint.start().then(() => {
  document.documentElement.classList.add("alive");
  if (still.matches) { label(false); paint.quiet(true); } else { label(true); begin(); }
}).catch(() => { button.hidden = true; });  // 움직임을 못 읽어도 그림과 링크는 그대로 쓸 수 있다
