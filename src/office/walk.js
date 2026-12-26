// 걷는 냥이의 길과 그림, 네오의 빛. MAO v0.3.0의 office-walk.js에서 가져와 이 사이트에 쓰는 것만 남겼다.
import { soft } from "./soft.js";
import { WALK } from "./walk-parts.js";
const TAU = Math.PI * 2;
/** 걷는 빠르기(초당 점), 네오 앞에서 구슬을 받는 시간, 일로 다녀오는 시간의 한도(초), 캣타워에서 뛰는 높이 */
export const PACE = 240, GIFT = .8, MOST = 6, LEAP = 90;
/** 일이 없을 때 다녀오는 곳. 한곳에만 몰리지 않게 냥이마다 가는 곳이 다르고, 한 곳에는 한 마리만 간다. way: 갈림길(cross)부터의 길. up: 도착해서 등을 보이고 서는가. host: 반기는 냥이 */
export const PLACE = {
  rack: { who: ["dock", "cube"], way: [[2160, 1070], [2205, 1124], [2205, 1160], [2060, 1165], [1950, 1172], [1870, 1200], [1800, 1192], [1650, 1186], [1622, 1100], [1600, 1008]], up: true },  // 랙 장비 앞. 컨테이너가 도는 서버를 살핀다
  lounge: { who: ["prompt", "loupe"], way: [...["j", "i", "h", "g", "f"].map((n) => WALK.node[n]), [1322, 800], [1352, 872]], up: true },  // 자판기 앞
  door: { who: ["scout", "aegis"], way: [[2160, 1070], [2205, 1124], [2330, 1163], [2475, 1152], [2590, 1150], [2698, 1144]], up: false, host: "prism" },  // 프리즘과 노아의 방 입구
};
/** 그 냥이가 다녀오는 곳의 이름 */
export const haunt = (id) => Object.keys(PLACE).find((k) => PLACE[k].who.includes(id));

const gap = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
export const length = (way) => way.reduce((s, p, i) => i ? s + gap(way[i - 1], p) : 0, 0);
/** 제자리에서 갈 곳까지의 길: 점의 목록. to는 "neo"(일) 또는 PLACE의 이름(쉬는 시간) */
export function trail(id, to) {
  const at = (n) => WALK.node[n], home = WALK.home[id];
  if (id === "loupe" && to === "lounge") return [home, ...PLACE.lounge.way.slice(1)];  // 루페는 책상 뒤로 나가면 가깝다
  return [home, ...WALK.way[id].map(at), ...to === "neo" ? [at("neo")] : PLACE[to].way];
}
/** 빠르기. 일로 갈 때 먼 냥이는 한도에 맞춰 서두르고, 쉬는 시간에는 천천히 걷는다 */
export const speed = (id, to) => to === "neo" ? Math.max(PACE, 2 * length(trail(id, to)) / (MOST - GIFT)) : id === "aegis" ? 280 : 200;
/** 두 냥이의 발이 이만큼 가까우면 몸이 겹친다(1보다 작으면 겹침) */
export const close = (a, b) => Math.hypot((a.x - b.x) / 100, (a.y - b.y) / 55);
/** 길에서 s만큼 간 자리와 가는 쪽. 되돌아올 때는 길을 뒤집어 넘긴다 */
export function along(way, s) {
  for (let i = 1; i < way.length; i++) {
    const [a, b] = [way[i - 1], way[i]], d = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (s <= d || i === way.length - 1) { const u = Math.min(1, s / (d || 1)); return { x: a[0] + (b[0] - a[0]) * u, y: a[1] + (b[1] - a[1]) * u, left: b[0] < a[0], up: b[1] < a[1], leg: i }; }
    s -= d;
  }
}
/** 발이 x에 있을 때 가구의 바닥선. 발의 y가 이보다 작으면 가구가 냥이 앞이다 */
export function floorAt(base, x) {
  let i = 0;
  while (i < base.length - 4 && x > base[i + 2]) i += 2;
  return base[i + 1] + (x - base[i]) * (base[i + 3] - base[i + 1]) / (base[i + 2] - base[i]);
}
/** 걷는 냥이 하나. o = { id, x, y, left, up, set: 앞뒤 말고 따로 정한 모습, far: 걸은 거리, lift: 뛰어오른 높이, flat: 몸이 눌린 만큼, ring: 가리켰을 때 두르는 테두리의 두께(화면의 점) }. 네 장이면 1234, 두 장이면 번갈아 */
export function drawCat(g, sheet, o) {
  const set = WALK.cats[o.id][o.set ?? (o.up ? "back" : "front")], z = WALK.scale, step = o.far / 26, [ax, ay, w, h, mid] = set[Math.floor(step) % set.length], bob = Math.abs(Math.sin(step * Math.PI / 2)) * 2.5 + (o.lift ?? 0);
  g.save(); g.translate(o.x, o.y);
  g.fillStyle = `rgba(40,30,70,${.2 * Math.max(0, 1 - (o.lift ?? 0) / 40)})`; g.beginPath(); g.ellipse(0, -4, 46, 14, 0, 0, TAU); g.fill();  // 뜨면 그림자가 옅어진다
  if (o.left) g.scale(-1, 1);
  if (o.flat) g.scale(1 + o.flat * .6, 1 - o.flat);
  const draw = () => g.drawImage(sheet, ax, ay, w, h, -mid, 3 - h / z - bob, w / z, h / z);
  if (o.ring) { g.shadowColor = "#ffc93c"; for (let i = 0; i < 8; i++) { g.shadowOffsetX = Math.cos(i * TAU / 8) * o.ring; g.shadowOffsetY = Math.sin(i * TAU / 8) * o.ring; draw(); } g.shadowColor = "transparent"; }
  draw();
  g.restore();
}
/** 네오의 책에서 피어나는 빛. 작은 그림에 한 번만 그려 두고 크게 늘려 쓴다(늘리면 가장자리가 부드럽다) */
export function makeGlow() {
  return [0, 1].map((odd) => {
    const n = 56;
    return soft(n, n, (g) => [["#8df0dc", "#c3a6ff", "#ffd36e"], ["#8fc8ff", "#ffa8d8"]][odd].forEach((hue, i) => {
      const m = -Math.PI / 2 + (i * 2 + odd - 2) * .62, p = g.createRadialGradient(n / 2, n / 2, 4, n / 2, n / 2, n / 2 - 2);
      p.addColorStop(0, hue); p.addColorStop(.6, hue + "b0"); p.addColorStop(1, hue + "00");
      g.fillStyle = p; g.globalAlpha = .3;
      for (const w of [.16, .28, .4, .52, .64]) { g.beginPath(); g.moveTo(n / 2, n / 2 + 3); g.arc(n / 2, n / 2, n / 2 - 2, m - w, m + w); g.closePath(); g.fill(); }  // 겹칠수록 가운데가 진하다
    }), 1);
  });
}
/** 몸보다 먼저 그린다. t는 시각, a는 세기(0~1). 두 장이 번갈아 밝아져 일렁인다 */
export function drawGlow(g, glow, t, a) {
  const [x, y] = WALK.neo.book, r = 215;
  g.save();
  glow.forEach((c, i) => { g.globalAlpha = a * (.62 + .2 * Math.sin(t * 1.6 + i * Math.PI)); g.drawImage(c, x - r, y - r, r * 2, r * 2); });
  g.restore();
}
/** 지식 구슬 */
export function drawOrb(g, x, y, t, hue = "#a98bff", r = 14) {
  g.save();
  let p = g.createRadialGradient(x, y, r * .5, x, y, r * 2.3); p.addColorStop(0, "#fffdf0dd"); p.addColorStop(.4, hue + "88"); p.addColorStop(1, hue + "00"); g.fillStyle = p; g.beginPath(); g.arc(x, y, r * 2.3, 0, TAU); g.fill();
  p = g.createRadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r); p.addColorStop(0, "#fff"); p.addColorStop(.35, "#fffaf0"); p.addColorStop(1, hue); g.fillStyle = p; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.lineWidth = 2.2; g.strokeStyle = "#4b3a7a"; g.stroke();
  g.fillStyle = hue; g.beginPath(); for (let k = 0; k < 8; k++) { const q = k & 1 ? r * .2 : r * .62, e = k * Math.PI / 4 + Math.sin(t) * .2; g.lineTo(x + Math.sin(e) * q, y - Math.cos(e) * q); } g.closePath(); g.fill();
  g.restore();
}
