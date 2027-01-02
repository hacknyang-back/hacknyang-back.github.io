// 바탕 그림 위에 얹는 움직임. MAO v0.3.0의 office-paint.js를 이 사이트의 이야기에 맞게 고쳐 썼다.
// 그림은 <img>가 보여 주고 이 캔버스는 움직이는 것만 그린다. 냥이는 다시 그리지 않고, 그림에서 테두리대로 오려(parts.js) 조금 늘이고 기울일 뿐이다.
// 금색 = 아르콘의 지시, 하늘색 = 네오의 지식. 다른 냥이끼리는 선을 긋지 않는다.
import { CATS } from "./cast.js";
import { PARTS } from "./parts.js";
import { GIFT, LEAP, PACE, PLACE, along, close, drawCat, drawGlow, drawOrb, floorAt, haunt, length, makeGlow, speed, trail } from "./walk.js";
import { createActors } from "./actors.js";
import { createArena } from "./arena.js";
import { createNap } from "./nap.js";
import { createPond } from "./pond.js";
import { soft } from "./soft.js";
import { createVisit } from "./visit.js";
import { WALK } from "./walk-parts.js";

export const [W, H] = PARTS.size;
const [VX, VY, VW, VH] = PARTS.view;  // 캔버스가 덮는 곳. 그림 전체가 아니라 건물 둘레만이다
const FPS = 24, INK = "#3b2519", TAU = Math.PI * 2, LONG_AGO = -99;
const SKY = "#59b7ff", GOLD = "#f2b01e";
const TIP = [1714, 409], BOARD = [1545, 470];  // 지휘봉 끝, 진행판으로 가는 길목
const NET = { x: 2446, y: 658, rx: 146, ry: 90 };  // 네오의 머리 위에 뜨는 지식 그물
const BRASS = ["#f0b01c", "#d9921a", "#f6c945"], TONE = ["yellow", "blue", "pink", "violet"], SLOTS = 6;
const HEAD = { scout: [1898, 628], atlas: [1992, 1092], neo: [2406, 753], archon: [1570, 372], snap: [1506, 1012], access: [973, 1264], prism: [2815, 1135], flow: [2896, 924] };  // 말풍선이 설 곳
const TAG = { dock: [2030, 668], archon: [1612, 640], neo: [2407, 1012], access: [961, 1445], prism: [2783, 1306], flow: [2902, 1098] };  // 이름표를 옮길 냥이
const ROAM = ["access", "arena"];  // 혼자 거니는 냥이. 가리키면 멈춰 선다
const SEEN = 652;  // 휴대폰의 작은 사무실에서 보이는 왼쪽 끝
const REACH = 1.5;  // 지시가 냥이에게 닿기까지(초)
const FILL = { stuck: "#ffd5cf", pass: "#d3f3d9" };
const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, ease = (v) => v * v * (3 - 2 * v), mix = (a, b, v) => a + (b - a) * v;
const FONT = getComputedStyle(document.documentElement).getPropertyValue("--round");  // 언어마다 다른 둥근 글꼴. site.css에 있다
const NOTE = ["M-9,9 a7.5,5.6 -20 1 0 11,-1.5 L2,-12 C8,-10 12,-6 10,1 C9,-3 6,-5 5.4,-5.4 L5.4,8 a7.5,5.6 -20 0 1 -14.4,1 Z",
  "M-13,10 a6.4,4.8 -20 1 0 9.6,-1 L-3.4,-5 L9,-8 L9,4 a6.4,4.8 -20 1 0 3.6,3 L12.6,-15 L-7,-10.5 L-7,5.6 a6.4,4.8 -20 0 0 -6,4.4 Z"].map((d) => new Path2D(d));

function bounds(a) {
  let x0 = 1e9, y0 = 1e9, x1 = 0, y1 = 0;
  for (let j = 0; j < a.length; j += 2) { x0 = Math.min(x0, a[j]); x1 = Math.max(x1, a[j]); y0 = Math.min(y0, a[j + 1]); y1 = Math.max(y1, a[j + 1]); }
  return [x0, y0, x1, y1];
}
function outline(a) {
  const p = new Path2D();
  for (let j = 0; j < a.length; j += 2) p[j ? "lineTo" : "moveTo"](a[j], a[j + 1]);
  p.closePath();
  return p;
}
/** 냥이마다 그림에서의 자리: 몸, 꼬리, 팔의 테두리와 축, 눈, 말풍선 자리 */
const CAST = Object.entries(CATS).map(([id, c], i) => {
  const q = PARTS.path[c.part], r = bounds(q.body), pin = PARTS.root[c.part];
  const o = { id, c, i, box: PARTS.box[c.part], body: outline(q.body), r, foot: [(r[0] + r[2]) / 2, r[3] - 3], head: HEAD[id] ?? [(r[0] + r[2]) / 2, r[1] - 2], beat: i * 1.7 % 5,
    eyes: [PARTS.box[`${c.part}.eye0`], PARTS.box[`${c.part}.eye1`]].filter(Boolean) };
  if (q.tail) {
    const t = bounds(q.tail), low = [];
    for (let j = 0; j < q.tail.length; j += 2) if (q.tail[j + 1] > t[3] - (t[3] - t[1]) * .16) low.push([q.tail[j], q.tail[j + 1]]);
    Object.assign(o, { tail: outline(q.tail), tr: t, tp: pin ?? low.reduce((s, p) => [s[0] + p[0] / low.length, s[1] + p[1] / low.length], [0, 0]) });
  }
  if (q.arm) Object.assign(o, { arm: outline(q.arm), ar: bounds(q.arm), ap: [1655, 486] });
  if (`${c.part}.body` in PARTS.sprite) o.sprite = { body: PARTS.sprite[`${c.part}.body`], tail: PARTS.sprite[`${c.part}.tail`] };  // 새로 앉은 냥이는 투명 그림이 따로 있다
  return o;
});
const BY = Object.fromEntries(CAST.map((o) => [o.id, o]));
const GUEST = { id: "guest", c: {}, beat: 0 };  // 문을 두드리는 손님. 우리 냥이가 아니라서 이름표도 링크도 없다
/** 냥이를 가릴 수 있는 가구 */
const FRONT = WALK.front.map((f) => ({ base: f.base, path: outline(f.path), r: bounds(f.path) }));
const tall = (id) => WALK.cats[id].front[0][3] / WALK.scale;

/** names: 냥이마다의 이름, pages: 지식 그물의 점 [{ at, links: [번호] }], known: 처음부터 보이는 점의 번호 */
export function createPaint({ canvas, picture, base, names, pages, known, onFrame }) {
  const g = canvas.getContext("2d"), box = PARTS.box;
  let img = null, atlas = null, steps = null, glow = null, k = 1, dpr = 1, clock = 0, on = true, still = false, held = null, raf = 0, last = 0, acc = 0, seen = true, shine = 0, tiny = false;
  const cats = Object.fromEntries(CAST.map((o) => [o.id, { st: "rest", label: "", at: LONG_AGO, flash: null }]));
  const walks = Object.fromEntries(CAST.filter((o) => o.c.walks).map((o) => [o.id, { id: o.id, way: trail(o.id, "neo"), s: 0, at: "home", to: "home", goal: "neo", stay: 0, stuck: 0, v: PACE, far: 0, back: false, side: 1, due: null, orb: false, got: 0, until: 0, then: null }]));
  const notes = new Map(), hops = {}, timers = [];
  const net = new Map(known.map((n) => [n, LONG_AGO]));  // 그물에 보이는 점과 보이기 시작한 때
  let streams = [], papers = [], orbs = [], bursts = [], booked = false;
  cats.guest = { st: "rest", label: "", at: LONG_AGO, flash: null };

  // ── 시간 ── 화면의 시계로 기다린다. 멈추거나 안 보이면 이야기도 함께 멈춘다
  const wait = (secs) => new Promise((then) => timers.push({ at: clock + secs, then }));
  const act = createActors(() => clock, (id) => ROAM.includes(id) && held?.id === id), visit = createVisit({ g, act, wait, now: () => clock }), nap = createNap({ act, wait, clear: vacate }), pond = createPond({ act, wait }), arena = createArena({ act, wait });

  // ── 걷기 ── 자리는 '제자리에서 시작하는 길(way) 위의 거리(s)' 하나로만 나타낸다
  const others = (w) => Object.values(walks).filter((x) => x.id !== w.id && x.at !== "home");
  const here = (w) => along(w.way, w.s);
  /** t초 뒤의 자리. 네오에게 간 냥이는 구슬을 받고 돌아오고, 쉬러 간 냥이는 서 있다. 제자리에 앉으면 null */
  function later(w, t) {
    const far = length(w.way);
    let { s } = w;
    if (w.at in PLACE || held?.id === w.id) return here(w);
    if (w.at === "neo") t -= Math.max(0, w.until - clock);
    else if (!w.at && w.to !== "home") { t -= (far - s) / w.v; if (t <= 0) return along(w.way, far + w.v * t); s = far; t = w.goal in PLACE ? 0 : t - GIFT; }
    if (t <= 0) return along(w.way, s);
    s -= w.v * t;
    return s > 0 ? along(w.way, s) : null;
  }
  /** 이대로 나서면 걷거나 서 있는 다른 냥이와 끝까지 겹치지 않는가. room은 둘 사이에 둘 거리 */
  function clear(w, room) {
    return others(w).every((x) => {
      for (let t = 0; t < 16; t += .05) { const p = later(w, t), q = later(x, t); if (!p || !q) return true; if (close(p, q) < room) return false; }
      return true;
    });
  }
  const leave = (w, plan, room = 1) => clear({ ...w, ...plan, at: null }, room) && Object.assign(w, plan, { at: null });
  /** 네오에게는 한 번에 한 마리만 간다. 먼저 일을 맡은 냥이가 먼저다 */
  const first = (w) => Object.values(walks).every((x) => x === w || (x.at === "home" || x.goal !== "neo") && (x.due === null || x.due >= w.due));
  const receive = (w) => Object.assign(w, { at: "neo", got: clock, until: clock + GIFT, due: null });
  const NEAR = .7;  // 이보다 가까우면 멈춘다. 나설 때 두는 거리(.75)보다 짧아야 계획대로 가던 냥이가 괜히 서지 않는다
  function stride(w, dt) {
    if (held?.id === w.id && w.at !== "home") return;  // 가리키는 동안에는 멈춰서 이쪽을 본다
    if (w.at === "home" && w.due !== null && first(w) && leave(w, { to: "neo", goal: "neo", way: trail(w.id, "neo"), v: speed(w.id, "neo") })) w.due = null;
    if (w.at === "neo" && clock >= w.until && leave(w, { to: "home" }, .75)) w.orb = true;
    if (w.at in PLACE && (w.due !== null || booked || clock >= w.until && !Object.values(walks).some((x) => x.due !== null))) leave(w, { to: "home" });  // 일이 생기면 바로 돌아오고, 남이 일하러 갈 때는 길을 비워 준다
    if (w.at) return;
    const go = w.v * dt, end = w.to === "home" ? 0 : length(w.way), s = end < w.s ? Math.max(end, w.s - go) : Math.min(end, w.s + go);
    const now = here(w), next = along(w.way, s), jams = others(w).filter((x) => { const q = here(x); return close(next, q) < NEAR && close(next, q) < close(now, q); });
    w.stuck = jams.length ? w.stuck + dt : 0;
    if (jams.length && w.stuck < 3) {  // 누가 가리켜서 멈춘 냥이를 만났다. 마주 오던 길이면 쉬러 나서던 쪽이 제자리로 돌아가고, 아니면 조금 기다린다
      const meets = jams.some((x) => !x.at && [...Array(30).keys()].some((i) => { const q = later(x, i * .1); return q && close(now, q) < .5; }));
      if (meets && w.to in PLACE && w.due === null) w.to = "home";
      return;
    }
    w.far += go; w.back = end < w.s; w.s = s;
    if (w.s === end) {
      w.at = w.to;
      if (w.at === "neo") receive(w);
      else if (w.at in PLACE) { w.until = clock + w.stay; const { host } = PLACE[w.at]; if (host && !act.out(host)) hops[host] = clock; }
      else if (w.orb) { bursts.push({ at: clock, x: BY[w.id].foot[0], y: BY[w.id].r[1] + 60 }); w.orb = false; w.then?.(); w.then = null; }
    }
    w.side += ((facing(w).left ? -1 : 1) - w.side) * Math.min(1, dt * 9);
  }
  function facing(w) {
    const p = along(w.way, w.s);
    if (held?.id === w.id) return { ...p, left: false, up: false };
    if (w.at) return { ...p, left: false, up: Boolean(PLACE[w.at]?.up) };
    return w.back ? { ...p, left: !p.left, up: !p.up } : p;
  }
  /** 자리를 비운 냥이면 그 냥이의 걸음, 앉아 있으면 null */
  const away = (o) => { const w = walks[o.id]; return act.out(o.id) ? { id: o.id, acts: true } : w && w.at !== "home" ? w : null; };
  function pose(w) {
    if (w.acts) { const p = act.pose(w.id); return { ...p, lift: (p.lift ?? 0) + hop(clock - (hops[w.id] ?? LONG_AGO)) * 34 }; }
    const p = facing(w), leap = w.id === "aegis" && p.leg === 1 ? Math.sin(Math.PI * Math.min(1, w.s / Math.hypot(w.way[1][0] - w.way[0][0], w.way[1][1] - w.way[0][1]))) * LEAP : 0;
    return { ...p, id: w.id, far: w.at || held?.id === w.id ? 26 : w.far, lift: leap + (still ? 0 : hop(clock - (hops[w.id] ?? LONG_AGO)) * 34) };
  }
  const rect = (o) => { const w = away(o); if (!w) return o.r; const p = pose(w), h = tall(o.id); return [p.x - 60, p.y - h - p.lift, p.x + 60, p.y + 3 - p.lift]; };
  const head = (o) => { if (!away(o)) return o.head; const [x0, y0, x1] = rect(o); return [(x0 + x1) / 2, y0]; };

  // ── 오려 내기 ── 화면 크기에 맞춰 한 번만 만들어 두고 계속 쓴다
  const cuts = new Map(), seats = new Map();
  let ball = null, haze = null;
  function cut(r, pad) {
    const z = Math.min(1.15, k * 1.35), x = Math.floor(r[0] - pad), y = Math.floor(r[1] - pad), c = document.createElement("canvas");
    c.width = Math.ceil((Math.ceil(r[2] + pad) - x) * z); c.height = Math.ceil((Math.ceil(r[3] + pad) - y) * z);
    const q = c.getContext("2d");
    q.imageSmoothingQuality = "high"; q.scale(z, z); q.translate(-x, -y);
    return [{ c, x, y, w: c.width / z, h: c.height / z }, q];
  }
  const copy = (q, [x, y, w, h]) => { const f = img.naturalWidth / W; q.drawImage(img, x * f, y * f, w * f, h * f, x, y, w, h); };
  const square = (b) => [b[0], b[1], b[0] + b[2], b[1] + b[3]];
  const empty = (q, [x, y, w, h, ax, ay, on = 0]) => q.drawImage(steps[on], ax, ay, w, h, x, y, w, h);
  /** 오려 낸 조각에 함께 찍힌 냥이를 빈자리 그림으로 덮어 지운다 */
  function vacate(q, { x, y, w, h }) { for (const e of Object.values(WALK.seat)) if (e[0] < x + w && e[0] + e[2] > x && e[1] < y + h && e[1] + e[3] > y) empty(q, e); }
  const sheetOf = (e) => e[6] ? steps[e[6]] : atlas;  // 새 냥이 다섯의 조각은 five.webp에 따로 있다
  const piece = (q, e) => { const [x, y, w, h, ax, ay] = e; q.drawImage(sheetOf(e), ax, ay, w, h, x, y, w, h); };
  function build() {
    for (const o of CAST) {
      const b = o.box, [plate, p] = cut(square(b), 0), made = { plate };  // 뒤에 메운 바탕: 냥이 테두리 안쪽만
      for (const a of [o.body, o.tail, o.arm]) if (a) { p.fill(a); p.lineWidth = 3.4; p.lineJoin = "round"; p.stroke(a); }
      p.globalCompositeOperation = "source-in"; piece(p, b);
      for (const [name, r] of [["body", o.r], ["tail", o.tr], ["arm", o.ar]]) if (o[name]) {
        const from = o.sprite?.[name], [one, q] = cut(from ? square(from) : r, 3);
        if (from) piece(q, from); else { q.save(); q.clip(o[name]); copy(q, b); q.restore(); }
        made[name] = one;
      }
      made.eyes = o.eyes.map((e) => { const [one, q] = cut(square(e), 0); copy(q, e); return one; });
      cuts.set(o.id, made);
    }
    for (const f of FRONT) {  // 걷는 냥이 앞에 다시 덮을 가구
      const [one, q] = cut(f.r, 2), r = [one.x, one.y, one.w, one.h];
      q.clip(f.path); copy(q, r);
      vacate(q, one);
      for (const o of CAST) if (o.sprite && !(o.box[0] > f.r[2] || o.box[0] + o.box[2] < f.r[0] || o.box[1] > f.r[3] || o.box[1] + o.box[3] < f.r[1])) put(cuts.get(o.id).plate, q);  // 가구에 겹쳐 찍힌 새 냥이를 지운다
      f.cut = one;
    }
    for (const [id, e] of Object.entries(WALK.seat)) { const [one, q] = cut(square(e), 0); empty(q, e); seats.set(id, one); }
    visit.build(cut, copy); nap.build(cut, copy);
    glow ??= makeGlow();
    ball ??= { c: soft(68, 68, (q) => drawOrb(q, 34, 34, 0, SKY)), w: 68, h: 68 };
    haze ??= soft(330, 330, (q) => {
      const c = q.createRadialGradient(165, 165, 10, 165, 165, 165); c.addColorStop(0, "rgba(40,34,92,.62)"); c.addColorStop(.62, "rgba(48,44,112,.42)"); c.addColorStop(1, "rgba(60,60,140,0)");
      q.fillStyle = c; q.fillRect(0, 0, 330, 330);
    }, 1);
  }
  const put = (one, q = g) => { q.imageSmoothingQuality = "low"; q.drawImage(one.c, one.x, one.y, one.w, one.h); q.imageSmoothingQuality = "medium"; };

  // ── 냥이 ──
  const hop = (dt) => dt > 0 && dt < 1.1 ? Math.abs(Math.sin(dt / 1.1 * TAU)) * (1 - dt / 1.1) : 0;
  function cat(o) {
    const now = cats[o.id], made = cuts.get(o.id), c = clock + o.beat, sleepy = o.c.nap;
    let up = 1 + (sleepy ? .017 : .011) * (.5 - .5 * Math.cos(c / (sleepy ? 4.6 : 3.4) * TAU)), lean = 0, wag = Math.sin(c * 1.5) * 3.5;
    if (now.st === "work") { up += (c % 2.6 < 1.9 ? Math.abs(Math.sin(c * 7.5)) : 0) * .012; wag = Math.sin(c * 3.2) * 6; }
    if (now.st === "stuck") { lean = c % 1.8 < .8 ? Math.sin(c * 26) * 1.3 : 0; wag = Math.sin(c * 9) * 5; }
    if (o.id === "access") wag = Math.sin(c * 5) * 7;
    if (o.id === "atlas") lean += Math.sin(c * 2.4) * .8;
    if (hops[o.id] !== undefined) up += hop(clock - hops[o.id]) * .075;
    if (still) { up = 1; lean = 0; wag = 0; }
    if (o.id === "neo") { drawGlow(g, glow, clock, .55 + .45 * shine); }
    const { foot } = o;
    if (made.tail) { g.save(); g.translate(...o.tp); g.rotate(wag * Math.PI / 180); g.translate(-o.tp[0], -o.tp[1]); put(made.tail); g.restore(); }
    g.save(); g.translate(...foot); g.rotate(lean * Math.PI / 180); g.scale(1 - (up - 1) * .35, up);
    g.translate(-foot[0], -foot[1]);
    if (held === o) { g.strokeStyle = o.id === "neo" ? "#bfe6ff" : "#ffc93c"; g.lineWidth = tiny ? 30 : 13; g.lineJoin = "round"; g.stroke(o.body); }
    put(made.body);
    if (o.eyes.length && !still) blink(o, made, c);
    if (made.arm) {
      const lead = streams.some((x) => clock - x.at < 3) ? 11 : 4.5;
      g.translate(...o.ap); g.rotate((still ? 0 : Math.sin(clock * (lead > 5 ? 5.2 : 2.1)) * lead - lead * .35) * Math.PI / 180); g.translate(-o.ap[0], -o.ap[1]); put(made.arm);
    }
    g.restore();
    sweat(o, now);
  }
  function sweat(o, now) {
    if (now.st !== "stuck") return;
    const r = rect(o);
    for (const d of [0, .5]) {
      const u = still ? .4 + d * .3 : (clock * .9 + d) % 1, x = r[2] - 14 + u * 16, y = r[1] + 22 - Math.sin(u * 3) * 14 + d * 20;
      g.globalAlpha = 1 - u * u; g.beginPath(); g.moveTo(x, y - 11); g.quadraticCurveTo(x + 9, y + 3, x, y + 7); g.quadraticCurveTo(x - 9, y + 3, x, y - 11);
      g.fillStyle = "#7fd0f5"; g.fill(); g.lineWidth = 3; g.strokeStyle = INK; g.stroke(); g.globalAlpha = 1;
    }
  }
  /** 자리를 비운 냥이. 그린 직후, 바닥선이 발보다 아래에 있는 가구를 그 둘레에만 다시 덮는다 */
  function walker(o, w) {
    if (o.id === "sleeper" && nap.hidden) return;
    const p = pose(w), sway = p.lean ?? (w.at && !still ? Math.sin((clock + o.beat) * 1.8) * 1.3 * Math.PI / 180 : 0);
    g.save(); g.translate(p.x, p.y); g.rotate(sway); g.translate(-p.x, -p.y);
    drawCat(g, steps[WALK.cats[o.id].on ?? 0], { ...p, ring: held === o ? 6.5 * k : 0 });
    g.restore();
    const b = [p.x - 95, p.y - 185 - p.lift, p.x + 95, p.y + 20];
    g.save(); g.beginPath(); g.rect(b[0], b[1], b[2] - b[0], b[3] - b[1]); g.clip();
    for (const f of FRONT) if (f.r[0] < b[2] && f.r[2] > b[0] && f.r[1] < b[3] && f.r[3] > b[1] && p.y < floorAt(f.base, p.x)) put(f.cut);
    visit.over(p, put); nap.over(p, put);
    g.restore();
    sweat(o, cats[o.id]);
  }
  /** 눈 깜빡임 */
  function blink(o, made, c) {
    const q = (c + o.i * .9) % 4.3, shut = q < .2 ? Math.max(.08, Math.abs(q - .1) / .1) : 1;
    if (shut >= 1) return;
    o.eyes.forEach((e, j) => {
      const m = e[1] + e[3] * .54;
      g.drawImage(sheetOf(e), e[4], e[5], e[2], e[3], e[0], e[1], e[2], e[3]);
      g.drawImage(made.eyes[j].c, e[0], m - e[3] * .54 * shut, e[2], e[3] * shut);
    });
  }

  // ── 네오의 지식(하늘색) ──
  const knot = (n) => { const [x, y] = pages[n].at, t = still ? 0 : clock; return [NET.x + x * NET.rx + Math.sin(t * .5 + n * 1.7) * 5, NET.y + y * NET.ry + Math.cos(t * .42 + n * 2.3) * 5]; };
  /** 책 위에 떠서 천천히 움직이는 지식 그물. 배운 것이 쌓이면 점과 선이 는다 */
  function web() {
    const age = (n) => still ? 1 : clamp((clock - net.get(n)) / .9);
    g.save(); g.lineCap = "round";
    g.drawImage(haze, NET.x - 165, NET.y - 165 * .68, 330, 330 * .68);
    for (const [w, c] of [[6, "rgba(89,183,255,.34)"], [2.1, "#d6efff"]]) {
      g.lineWidth = w; g.strokeStyle = c; g.beginPath();
      for (const n of net.keys()) for (const m of pages[n].links) if (net.has(m) && (n < m || !pages[m].links.includes(n))) {
        const a = knot(n), b = knot(m), u = Math.min(age(n), age(m));
        g.moveTo(...a); g.lineTo(mix(a[0], b[0], u), mix(a[1], b[1], u));
      }
      g.stroke();
    }
    for (const [n, at] of net) {
      const [x, y] = knot(n), t = clock - at, pop = !still && t < 1.6 ? 1 + 1.6 * (1 - t / 1.6) : 1, r = (6.4 + pages[n].links.length * .9) * pop * (still ? 1 : 1 + .1 * Math.sin(clock * 2 + n));
      g.globalAlpha = .4; g.fillStyle = SKY; g.beginPath(); g.arc(x, y, r * 2, 0, TAU); g.fill(); g.globalAlpha = 1;
      g.fillStyle = "#f4fbff"; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.lineWidth = 2; g.strokeStyle = n % 3 ? "#59b7ff" : "#9b7be0"; g.stroke();
    }
    g.restore();
  }
  /** 냥이를 가리키면 네오에게서 그 냥이로 빛줄기가 간다. 네오를 가리키면 모두에게 간다 */
  function beam(o, a = 1) {
    const [x0, y0] = WALK.neo.book, r = rect(o), x1 = (r[0] + r[2]) / 2, y1 = (r[1] + r[3]) / 2, far = Math.hypot(x1 - x0, y1 - y0), mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - 60 - far * .14;
    const pos = (u) => { const v = 1 - u; return [v * v * x0 + 2 * v * u * mx + u * u * x1, v * v * y0 + 2 * v * u * my + u * u * y1]; };
    g.save(); g.lineCap = "round"; g.globalAlpha = a;
    for (const [w, c] of [[13, "rgba(89,183,255,.28)"], [4.5, "#8fd2ff"], [1.6, "#ffffff"]]) { g.lineWidth = w; g.strokeStyle = c; g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo(mx, my, x1, y1); g.stroke(); }
    if (!still) for (let i = 0; i < 3; i++) { const [x, y] = pos((clock * .55 + i / 3) % 1); g.fillStyle = "#fff"; g.beginPath(); g.arc(x, y, 6, 0, TAU); g.fill(); g.lineWidth = 2; g.strokeStyle = SKY; g.stroke(); }
    g.restore();
  }
  const drawBall = (x, y, z) => g.drawImage(ball.c, x - ball.w / 2 * z, y - ball.h / 2 * z, ball.w * z, ball.h * z);
  /** 걷는 냥이가 들고 가는 구슬과, 자리에 앉은 냥이에게 날아가거나 네오에게 돌아가는 구슬 */
  function gifts() {
    for (const w of Object.values(walks)) {
      const giving = w.at === "neo";
      if (w.at === "home" || !giving && !w.orb) continue;
      const p = pose(w), u = giving ? ease(clamp((clock - w.got) / (w.until - w.got))) : 1, [bx, by] = WALK.neo.book;
      drawBall(mix(bx, p.x + w.side * 70, u), mix(by, p.y - 122 - p.lift + Math.sin(clock * 3) * 4, u) - Math.sin(u * Math.PI) * 30, mix(.35, 1, u));
    }
    for (const f of orbs) {
      const u = clamp((clock - f.at) / f.d), pos = (v) => arc(f.a, f.b, ease(clamp(v)));
      if (u >= 1) continue;
      g.lineCap = "round";
      for (let i = 0; i < 14; i++) { const v = u - i * .016; if (v <= 0) break; const [x, y] = pos(v), [x2, y2] = pos(v - .016); g.globalAlpha = (1 - i / 14) * .75; g.lineWidth = 9 * (1 - i / 16); g.strokeStyle = i & 1 ? "#cdeaff" : SKY; g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke(); }
      g.globalAlpha = 1; drawBall(...pos(u), 1);
    }
    for (const b of bursts) { const u = (clock - b.at) / .8; for (let i = 0; i < 6; i++) { const a = i * TAU / 6 + .4; star(b.x + Math.cos(a) * (24 + u * 70), b.y + Math.sin(a) * (20 + u * 56), 12, clamp(1 - u), b.gold); } }
  }

  // ── 아르콘의 지시(금색) ── 일을 맡은 냥이에게만 간다
  function way([hx, hy]) {
    const x = hx, y = hy + 12, dx = x - TIP[0], dy = y - TIP[1], far = Math.hypot(dx, dy);
    const a = dx > 0 ? [TIP[0] + dx * .22 + 40, TIP[1] - 60 + dy * .1] : dy < 60 ? [1650, 190] : [1910, 640], b = dx > 0 ? [x - dx * .12, y - 90 - far * .16] : dy < 60 ? [1360, 170] : [x + 150, y - 190];
    return (u) => { const v = 1 - u, q = v * v * v, r = 3 * v * v * u, t = 3 * v * u * u, w = u * u * u; return [q * TIP[0] + r * a[0] + t * b[0] + w * x, q * TIP[1] + r * a[1] + t * b[1] + w * y]; };
  }
  function tune(x, y, i, z, a = 1, r = 0) {
    g.save(); g.translate(x, y); g.rotate(r); g.scale(z, z); g.globalAlpha = a; g.lineJoin = "round"; g.strokeStyle = "#fffdf2"; g.lineWidth = 7;
    g.stroke(NOTE[i % 2]); g.fillStyle = BRASS[i % 3]; g.fill(NOTE[i % 2]); g.restore();
  }
  function star(x, y, r, a, gold) {
    g.globalAlpha = a; g.beginPath();
    for (let i = 0; i < 8; i++) { const q = i & 1 ? r * .3 : r, z = i * Math.PI / 4; g.lineTo(x + Math.sin(z) * q, y - Math.cos(z) * q); }
    g.closePath(); g.fillStyle = gold ? "#fff6b8" : "#eaf7ff"; g.fill(); g.lineWidth = 2; g.strokeStyle = gold ? "#f0b83a" : SKY; g.stroke(); g.globalAlpha = 1;
  }
  function orders() {
    for (const one of streams) {
      const dt = clock - one.at;
      if (dt < REACH || !one.end) one.end = head(BY[one.id]);
      const pos = way(one.end), front = ease(clamp(dt / REACH)), tail = ease(clamp((dt - 2.4) / 1.5)), N = 44;
      if (tail >= 1) continue;
      g.lineCap = "round";
      for (const [w, col] of [[10, "rgba(255,250,220,.5)"], [3.4, GOLD]]) {
        g.lineWidth = w; g.strokeStyle = col; g.beginPath();
        for (let l = -1.5; l <= 1.5; l++) for (let i = 0; i <= N; i++) {
          const u = mix(tail, front, i / N), [x, y] = pos(u), [x2, y2] = pos(Math.min(1, u + .01)), d = Math.hypot(x2 - x, y2 - y) || 1, pinch = Math.sin(Math.PI * clamp(u * 1.04 + .02)), f = l * 11 * pinch + Math.sin(u * 9 - clock * 4) * 9 * pinch;
          g[i ? "lineTo" : "moveTo"](x - (y2 - y) / d * f, y + (x2 - x) / d * f);
        }
        g.stroke();
      }
      for (let i = 0; i < 6; i++) { const u = dt / 2.6 - i * .13; if (u <= tail || u >= front) continue; const [x, y] = pos(u); tune(x, y + Math.sin(clock * 5 + i) * 9, i, 1.45, clamp(Math.min(u, 1 - u) * 9), Math.sin(clock * 3 + i) * .16); }
      if (front >= 1) { const [x, y] = one.end; for (let i = 0; i < 5; i++) { const z = i * TAU / 5 + clock, r = 46 + (dt - 1.5) * 26; if (r < 100) star(x + Math.cos(z) * r, y + 60 + Math.sin(z) * r * .8, 13, clamp((100 - r) / 40), true); } }
    }
  }

  // ── 진행판, 서류, 말풍선 ──
  const cell = (col, slot) => { const x = [1720, 1782.5, 1846, 1910.5][col] + (slot & 1 ? 28.5 : 2); return [x, 290.3 + (x - 1722) * .5494 + 4 + (slot >> 1) * 25.5]; };
  function board() {
    for (const n of [...notes.values()].sort((a, b) => a.at - b.at)) {
      const t = clock - n.at, u = still ? 1 : ease(clamp(t / .9)), a = cell(n.from, n.slot), b = cell(n.col, n.slot), x = mix(a[0], b[0], u), y = mix(a[1], b[1], u) - Math.sin(u * Math.PI) * 26 * (n.from !== n.col);
      const p = box[n.mark === "done" ? "green" : TONE[n.slot % 4]], z = .82 * (t < .5 && n.from === n.col && !still ? 1 + (1 - t / .5) * .6 : 1);
      g.drawImage(atlas, p[4], p[5], p[2], p[3], x, y, p[2] * z, p[3] * z);
      if (n.mark !== "stuck") continue;
      g.beginPath(); g.arc(x + 23, y + 8, 7.5, 0, TAU); g.fillStyle = "#e5484d"; g.fill(); g.lineWidth = 2; g.strokeStyle = INK; g.stroke();
      g.fillStyle = "#fff"; g.fillRect(x + 21.8, y + 3.6, 2.6, 5.4); g.fillRect(x + 21.8, y + 10.2, 2.6, 2.4);
    }
  }
  function sheet(x, y, z, ok, r = 0) {
    g.save(); g.translate(x, y); g.rotate(r); g.scale(z, z); g.beginPath(); g.moveTo(-24, 2); g.lineTo(2, -13); g.lineTo(26, 0); g.lineTo(0, 15); g.closePath();
    g.fillStyle = "#fff"; g.fill(); g.lineWidth = 3.6; g.lineJoin = "round"; g.strokeStyle = INK; g.stroke(); g.lineWidth = 2; g.strokeStyle = "#a79a92"; g.beginPath();
    for (const i of [-1, 0, 1]) { g.moveTo(-9 + i * 6, 4 + i * 3.4 - 2); g.lineTo(4 + i * 6, -4 + i * 3.4 - 2); }
    g.stroke();
    if (ok > 0) {  // 통과의 발도장
      const f = 1 + (1 - ok) * 1.6;
      g.globalAlpha = ok; g.fillStyle = "#e4574f";
      for (const [a, b, c] of [[2, 3, 5.6], [-6, -3, 2.7], [-1, -7, 2.7], [6, -6, 2.7], [10, -1, 2.7]]) { g.beginPath(); g.ellipse(a * f, b * f * .8, c * f, c * f * .8, 0, 0, TAU); g.fill(); }
    }
    g.restore();
  }
  const arc = (a, b, u) => [mix(a[0], b[0], u), mix(a[1], b[1], u) - Math.sin(u * Math.PI) * (60 + Math.hypot(b[0] - a[0], b[1] - a[1]) * .16)];
  function sheets() {
    for (const p of papers) {
      const u = clamp((clock - p.at) / p.d), [x, y] = arc(p.a, p.b, ease(u));
      if (clock < p.at || u >= 1 && p.ok === undefined) continue;
      if (p.ok) { const t = clock - p.at - p.d; if (t < 1.5) { g.globalAlpha = clamp((1.5 - t) * 3); sheet(p.b[0] + 78, p.b[1] + 24, 1.9, clamp(t / .22)); g.globalAlpha = 1; } }
      else sheet(x, y, 1.5, 0, Math.sin(u * Math.PI) * .3);
    }
  }
  function bubble(x, y, text, o = {}) {
    const fs = Math.max(27, (tiny ? 11.5 : 14) * dpr / k);
    g.font = `${fs}px ${FONT}`;
    const w = g.measureText(text).width + fs * 1.25 + (o.dot ? fs * .7 : 0), h = fs * 1.72, tip = fs * .5, r = h / 2;
    x = clamp(x, (tiny ? SEEN : VX) + w / 2 + 8, VX + VW - w / 2 - 8);
    const x0 = x - w / 2, y0 = y - tip - h, pop = still ? 1 : 1 + .16 * Math.sin(clamp(o.pop / .35) * Math.PI);
    g.save(); g.translate(x, y); g.scale(pop, pop); g.translate(-x, -y); g.beginPath(); g.moveTo(x0 + r, y0); g.arcTo(x0 + w, y0, x0 + w, y0 + h, r); g.arcTo(x0 + w, y0 + h, x0, y0 + h, r);
    g.lineTo(x + tip * .8, y0 + h); g.lineTo(x, y); g.lineTo(x - tip * .5, y0 + h); g.arcTo(x0, y0 + h, x0, y0, r); g.arcTo(x0, y0, x0 + w, y0, r); g.closePath();
    g.fillStyle = o.fill ?? "#fff"; g.fill(); g.lineWidth = Math.max(4, 1.8 * dpr / k); g.lineJoin = "round"; g.strokeStyle = INK; g.stroke();
    let tx = x0 + fs * .62;
    if (o.dot) { g.fillStyle = "#35b06a"; g.beginPath(); g.arc(tx + fs * .2, y0 + h / 2, fs * .23 * (still ? 1 : 1 + .25 * Math.sin(clock * 6)), 0, TAU); g.fill(); tx += fs * .7; }
    g.fillStyle = INK; g.textBaseline = "middle"; g.textAlign = "left"; g.fillText(text, tx, y0 + h / 2 + fs * .05); g.restore();
  }
  /** 휴대폰 폭에서는 이름표 스무 장이 냥이를 덮는다. 누른 냥이, 아니면 방금 말을 꺼낸 냥이 하나만 이름과 말풍선을 단다 */
  const since = (o) => cats[o.id].flash && clock < cats[o.id].flash.end ? cats[o.id].flash.at : cats[o.id].label ? cats[o.id].at : LONG_AGO;
  function talk() {
    const talkers = act.out("guest") ? [...CAST, GUEST] : CAST;
    const lead = tiny && (held ?? talkers.reduce((a, b) => since(b) > since(a) ? b : a)), shown = (o) => !tiny || o === lead && (o === held || since(o) > LONG_AGO);
    for (const o of CAST) {  // 이름표
      if (!names[o.id] || !shown(o)) continue;
      const fs = Math.max(23, (tiny ? 11.5 : 12.5) * dpr / k), r = away(o) && rect(o), [x, y] = r ? [(r[0] + r[2]) / 2, r[3] + fs * .35] : TAG[o.id] ?? [o.foot[0], o.foot[1] + fs * .35], h = fs * 1.45;
      g.font = `${fs}px ${FONT}`;
      const w = g.measureText(names[o.id]).width + fs;
      g.beginPath(); g.roundRect(x - w / 2, y - h / 2, w, h, h / 2); g.fillStyle = o.id === "archon" ? "#ffc93c" : o.id === "neo" ? "#bfe6ff" : INK; g.fill();
      g.fillStyle = o.c.core ? INK : "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(names[o.id], x, y + fs * .05);
    }
    for (const o of talkers) {
      const now = cats[o.id], [x, y] = head(o);
      if (held === o || !shown(o)) continue;  // 소개 풍선과 겹치지 않게
      if (now.flash && clock < now.flash.end) bubble(x, y, now.flash.label, { fill: now.flash.fill, pop: clock - now.flash.at });  // 잠깐 하는 말이 먼저다
      else if (now.label) bubble(x, y, now.label, { dot: now.st === "work", fill: FILL[now.st], pop: clock - now.at });
    }
  }
  /** 먼 것부터 */
  const depth = (o) => { const w = away(o); return w ? pose(w).y : o.c.walks && o.id !== "aegis" ? WALK.home[o.id][1] : o.r[3]; };
  function draw() {
    if (!img) return;
    streams = streams.filter((x) => clock - x.at < 4);
    papers = papers.filter((p) => clock - p.at < p.d + 1.6);
    orbs = orbs.filter((f) => clock - f.at < f.d);
    bursts = bursts.filter((b) => clock - b.at < .8);
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, canvas.width, canvas.height); g.setTransform(k, 0, 0, k, -VX * k, -VY * k); g.imageSmoothingQuality = "medium";
    board();
    for (const o of CAST) put(away(o) ? seats.get(o.id) : cuts.get(o.id).plate);  // 빈자리부터 모두 깔고, 그 위에 냥이를 먼 순서로 그린다
    visit.under(put);
    web();
    if (held?.id === "neo") for (const o of CAST) if (o.id !== "neo" && names[o.id]) beam(o, .8);
    for (const [o] of (act.out("guest") ? [...CAST, GUEST] : CAST).map((o) => [o, depth(o)]).sort((a, b) => a[1] - b[1])) { const w = away(o); if (w) walker(o, w); else cat(o); }
    if (held && held.id !== "neo") beam(held);
    gifts(); visit.shine(star, tiny); sheets(); orders(); talk(); onFrame?.();
  }

  // ── 돌리기 ── 화면에 안 보이거나 멈춰 두면 돌지 않는다
  const live = () => on && !still && seen && !document.hidden && img;
  function tick(now) {
    raf = 0;
    if (!live()) { last = 0; return; }
    raf = requestAnimationFrame(tick);
    if (!last) last = now;
    acc += Math.min(200, now - last); last = now;
    if (acc < 1000 / FPS - 2) return;
    const dt = acc / 1000;
    clock += dt; acc = 0;
    for (let i = timers.length - 1; i >= 0; i--) if (clock >= timers[i].at) timers.splice(i, 1)[0].then();
    for (const w of Object.values(walks)) stride(w, dt);
    act.step(dt); visit.step(dt);
    shine += ((orbs.length || Object.values(walks).some((w) => w.at === "neo") ? 1 : 0) - shine) * Math.min(1, dt * 3);
    draw();
  }
  const wake = () => { if (live() && !raf) { last = 0; raf = requestAnimationFrame(tick); } };
  function size() {
    tiny = canvas.clientWidth < VW * .232;  // 바탕 그림의 폭이 화면에서 917점보다 좁을 때
    dpr = Math.min(tiny ? 3 : 2, devicePixelRatio || 1);
    const w = Math.min(VW, Math.round(canvas.clientWidth * dpr));
    if (!w || !img || canvas.width === w) return;
    canvas.width = w; canvas.height = Math.round(w * VH / VW); k = w / VW; dpr = w / canvas.clientWidth;
    build(); draw();
  }
  const load = async (url) => { const i = new Image(); i.src = url; await i.decode(); return i; };
  const fly = (a, b, d) => { orbs.push({ a, b, at: clock, d }); return wait(d); };
  const home = (o) => [(o.r[0] + o.r[2]) / 2, o.r[1] + 40];

  return {
    get moving() { return Boolean(live()); },
    get clock() { return clock; },
    walkers: Object.keys(walks),
    async start() {
      const at = (f) => new URL(f, base).href, [a, ...s] = await Promise.all([load(at("cats.webp")), load(at("walk.webp")), load(at("visit.webp")), load(at("five.webp")), picture.decode()]);
      await document.fonts?.load(`27px ${FONT}`, Object.values(names).join("")).catch(() => {});
      [img, atlas, steps] = [picture, a, s];
      new IntersectionObserver(([e]) => { seen = e.isIntersecting; wake(); }).observe(canvas);
      new ResizeObserver(size).observe(canvas);
      document.addEventListener("visibilitychange", wake);
      size(); wake();
    },
    redo() { build(); draw(); },
    wait,
    say(id, st, label = "") { Object.assign(cats[id], { st, label, at: clock }); },
    flash(id, label, secs, fill) { cats[id].flash = { label, at: clock, end: clock + secs, fill }; },
    hop(id) { hops[id] = clock; if (!live()) draw(); },
    /** 새 일이 진행판에 붙는다 */
    arrive() { papers.push({ a: BY.atlas.head, b: BOARD, at: clock, d: 1.6 }); return wait(1.6); },
    /** 아르콘이 지휘봉으로 가리킨다 */
    order(id) { streams.push({ id, at: clock }); return wait(REACH); },
    /** 네오에게서 지식을 받는다: 걷는 냥이는 다녀오고, 앉은 냥이에게는 구슬이 날아간다 */
    async give(id) {
      const w = walks[id], o = BY[id];
      if (w) return new Promise((then) => { w.due = clock; w.then = then; });
      await fly(WALK.neo.book, home(o), 1.7);
      bursts.push({ at: clock, x: home(o)[0], y: home(o)[1] + 20 });
    },
    /** 쉬러 다녀오는 데 걸리는 시간(초). 길을 비켜 주느라 기다리는 시간까지 더한다 */
    outing: (id, stay) => 2 * length(trail(id, haunt(id))) / speed(id, haunt(id)) + stay + 6,
    /** 일이 없는 냥이가 쉬러 나선다. 셋이 나가 있거나, 그곳에 누가 있거나, 가는 길에 누구와 겹치면 나서지 않고 false. shut은 지금 막힌 곳 */
    browse(id, stay, shut) {
      const w = walks[id], out = others(w), to = haunt(id);
      if (booked || to === shut || w.at !== "home" || out.length > 2 || out.some((x) => x.goal === to) || Object.values(walks).some((x) => x.due !== null)) return false;
      return Boolean(leave(w, { to, goal: to, way: trail(id, to), v: speed(id, to), stay }));
    },
    /** 결과를 아르콘에게 보여 준다. 통과하면 발도장이 찍히고, 아니면 돌아온다 */
    show(id, ok) { papers.push({ a: BY[id].head, b: BY.archon.head, at: clock, d: 1.6, ok: ok || undefined }); return wait(1.6); },
    back(id) { papers.push({ a: BY.archon.head, b: BY[id].head, at: clock, d: 1.5 }); return wait(1.5); },
    cheer(id) { hops[id] = clock; bursts.push({ at: clock, x: home(BY[id])[0], y: home(BY[id])[1] + 20, gold: true }); },
    /** 배운 것이 네오의 위키로 간다. 처음 적는 쪽이면 그물에 점이 는다 */
    async learn(id, page) { await fly(home(BY[id]), knot(page), 1.9); const fresh = !net.has(page); net.set(page, clock); hops.neo = clock; return fresh; },
    note(key, col, mark) {
      if (col === null) return notes.delete(key);
      const n = notes.get(key);
      if (n) { if (n.col !== col) Object.assign(n, { from: n.col, at: clock }); return Object.assign(n, { col, mark }); }
      const used = new Set([...notes.values()].map((x) => x.slot));
      notes.set(key, { col, from: col, mark, at: clock, slot: [...Array(SLOTS).keys()].find((i) => !used.has(i)) ?? 0 });
    },
    known: () => [...net.keys()],
    play(v) { on = v; still = false; wake(); draw(); },
    quiet(v) { still = v; wake(); draw(); },
    hold(id) { const o = id ? BY[id] : null; if (held !== o) { held = o; if (!live()) draw(); } },
    /** 손님이 오는 장면(visit.js), 낮잠 고양이의 산책(nap.js), 액세스의 연못가 산책(pond.js), 아레나의 순찰(arena.js). acting은 그 장면에 나가 있는 고양이인가 */
    visit, nap, pond, arena, acting: act.out,
    /** 그곳에 쉬러 나간 냥이가 없는가 */
    idle: (place) => Object.values(walks).every((w) => w.at === "home" || w.goal !== place),
    /** 화면에 보이는 왼쪽 끝(그림의 x). 창이 좁으면 그림의 양옆이 잘린다 */
    get edge() { const r = canvas.getBoundingClientRect(); return VX + Math.max(0, -r.left) / r.width * VW; },
    /** true면 쉬러 가는 냥이를 붙잡아 두고, 이미 나선 냥이가 돌아오면 끝난다. false면 다시 보내 준다 */
    async book(v) { booked = v; while (booked && Object.values(walks).some((w) => w.goal in PLACE && w.at !== "home")) await wait(.3); },
    /** 냥이가 지금 있는 네모(그림의 점). 걷는 중이면 away가 참 */
    where(id) { const o = BY[id]; return { r: rect(o), away: Boolean(away(o)) }; },
  };
}
