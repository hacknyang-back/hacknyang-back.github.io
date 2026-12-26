// 문에 손님이 오는 장면: 손님이 길을 걸어와 문을 두드리면, 프리즘이 나가 무지갯빛으로 살펴보고 문을 열어 준다.
// 무엇을 언제 할지는 story.js가 정하고, 여기에는 길과 문과 빛이 있다. 좌표는 모두 바탕 그림의 점이다.
import { floorAt, length } from "./walk.js";
import { WALK } from "./walk-parts.js";

const { door: DOOR } = WALK, TAU = Math.PI * 2;
const ROAD = [[-90, 658], [547, 1000], [900, 1190], [1090, 1335], [1255, 1398], [1336, 1370]];  // 왼쪽 길에서 문 앞까지
const STEP = [[1336, 1370], [1288, 1394]];  // 두드린 뒤 한 걸음 물러선 자리
const LOBBY = [[1288, 1394], [1340, 1366], [1366, 1348], [1440, 1308], [1505, 1268], [1580, 1230], [1650, 1192], [1705, 1180], [1800, 1200], [1836, 1262], [1840, 1306]];  // 문에서 아틀라스의 책상 앞까지
const HALL = [[2799, 1290], [2700, 1130], [2590, 1150], [2440, 1195], [2290, 1165], [2205, 1160], [2060, 1165], [1950, 1172], [1870, 1200], [1800, 1192], [1650, 1186], [1560, 1214], [1405, 1222]];  // 프리즘의 자리에서 문 안쪽까지
const RAINBOW = ["#ff5a5f", "#ff9f43", "#ffe066", "#5fd38d", "#4dabf7", "#9b6dff"];
const SCAN = 2.6;  // 빛으로 살피는 시간(초)
const back = (way) => [...way].reverse(), clamp = (v) => Math.min(1, Math.max(0, v)), ease = (v) => v * v * (3 - 2 * v);
const shape = (a) => { const p = new Path2D(); for (let j = 0; j < a.length; j += 2) p.lineTo(a[j], a[j + 1]); p.closePath(); return p; };
const bounds = (a) => { const x = a.filter((_, i) => !(i & 1)), y = a.filter((_, i) => i & 1); return [Math.min(...x), Math.min(...y), Math.max(...x), Math.max(...y)]; };

export function createVisit({ g, act, wait, now }) {
  const { go, stand, pose, out, drop } = act;
  let doorway = 0, want = 0, light = null, tick = null, made = null;

  /** 문이 여닫히는 만큼 움직인다 */
  const step = (dt) => { doorway += Math.sign(want - doorway) * Math.min(Math.abs(want - doorway), dt / .55); };

  /** 문의 조각을 바탕 그림에서 오려 둔다. 화면 크기가 바뀔 때마다 paint.js의 build가 부른다 */
  function build(cut, copy) {
    const piece = (path, holes = []) => {
      const [one, q] = cut(bounds(path), 2);
      q.save(); q.clip(shape(path)); copy(q, [one.x, one.y, one.w, one.h]); q.restore();
      q.globalCompositeOperation = "destination-out"; for (const h of holes) q.fill(shape(h)); q.globalCompositeOperation = "destination-over";
      return [one, q];
    };
    const leaf = (x0, x1) => {  // 차양에 가린 윗부분은 유리색으로 채운다
      const y = (x) => 1317 + (x - 1311.5) * .56, path = [x0, y(x0) - 116, x1, y(x1) - 116, x1, y(x1), x0, y(x0)], [one, q] = piece(path, [DOOR.awning]);
      q.fillStyle = "#a6d2e6"; q.fill(shape(path));
      return [one, shape(path)];
    };
    made = { shut: piece(DOOR.wall)[0], open: piece(DOOR.wall, [DOOR.hole])[0], awning: piece(DOOR.awning)[0], left: leaf(1311.5, 1364.5), right: leaf(1364.5, 1419.5) };
  }
  /** 열린 문. 냥이보다 먼저 그린다 */
  function under(put) {
    if (!doorway) return;
    const turn = ease(doorway) * 1.4, c = Math.cos(turn), s = Math.sin(turn);
    g.save(); g.clip(shape(DOOR.hole));
    g.fillStyle = "#fff0c8"; g.fillRect(1300, 1190, 130, 200);
    g.fillStyle = "#fde4b0"; g.fill(shape([1330, 1330, 1420, 1280, 1510, 1330, 1420, 1380])); g.fill(shape([1240, 1280, 1330, 1230, 1420, 1280, 1330, 1330]));
    for (const [[one, edge], hinge, side] of [[made.left, 1311.5, 1], [made.right, 1419.5, -1]]) {
      const a = side * (side * c + s), b = side * (side * .56 * c - .55 * s) - .56;  // 경첩을 축으로 안쪽으로 연다
      g.save(); g.transform(a, b, 0, 1, hinge - a * hinge, -b * hinge); put(one);
      g.lineWidth = 7; g.strokeStyle = "#8d6a9f"; g.stroke(edge); g.lineWidth = 2.6; g.strokeStyle = "#2f1f3f"; g.stroke(edge); g.restore();
    }
    g.restore();
    put(made.awning);
  }
  /** 걷는 냥이 하나를 그린 뒤 앞벽과 차양으로 덮는다. 문밖에 있어도 차양 아래로 들어서면 차양이 서서히 덮는다 */
  function over(p, put) {
    if (p.x < 1080 || p.x > 1720 || p.y < 1000) return;
    const gap = p.y - floorAt(DOOR.base, p.x);
    if (gap < 0) { put(doorway ? made.open : made.shut); put(made.awning); }
    else if (gap < 14 && p.x > 1290 && p.x < 1450) { g.globalAlpha = 1 - gap / 14; put(made.awning); g.globalAlpha = 1; }
  }

  /** 프리즘이 든 유리로 들어간 흰빛이 무지개로 갈라져 손님을 위아래로 훑는다. 다 훑으면 확인 표시가 뜬다 */
  function shine(star, big) {
    if (light && out("prism") && out("guest")) {
      const t = now() - light, p = pose("prism"), q = pose("guest"), x = p.x - 43, y = p.y - 64, a = clamp(t * 5) * clamp((SCAN - t) * 5);
      const reach = q.y - 150 + 150 * (.5 - .5 * Math.cos(t / SCAN * TAU)), wide = 66;
      g.save(); g.globalAlpha = a; g.lineCap = "round";
      const ray = g.createLinearGradient(x - 170, y - 92, x, y); ray.addColorStop(0, "rgba(255,255,255,0)"); ray.addColorStop(.6, "#fff");
      g.strokeStyle = ray;
      for (const w of [17, 8]) { g.lineWidth = w; g.beginPath(); g.moveTo(x - 170, y - 92); g.lineTo(x, y); g.stroke(); }
      RAINBOW.forEach((hue, i) => {
        const l = q.x - wide + i * wide / 3, r = l + wide / 3 + .6, fade = g.createLinearGradient(0, y, 0, reach);
        fade.addColorStop(0, hue); fade.addColorStop(1, hue + "8c");
        g.fillStyle = fade; g.beginPath(); g.moveTo(x, y); g.lineTo(l, reach); g.lineTo(r, reach); g.closePath(); g.fill();
      });
      g.lineWidth = 5; g.strokeStyle = "#fff"; g.beginPath(); g.moveTo(q.x - wide, reach); g.lineTo(q.x + wide, reach); g.stroke();
      const glow = g.createRadialGradient(x, y, 2, x, y, 46); glow.addColorStop(0, "rgba(255,255,255,.95)"); glow.addColorStop(1, "rgba(255,255,255,0)");
      g.fillStyle = glow; g.beginPath(); g.arc(x, y, 46, 0, TAU); g.fill();
      g.restore();
    }
    if (tick && out("guest")) {
      const t = now() - tick, q = pose("guest"), z = (big ? 1.9 : 1) * (t < .3 ? 1.5 - t / .6 : 1), x = q.x, y = q.y - 200;
      if (t > 2) { tick = null; return; }
      g.save(); g.globalAlpha = clamp((2 - t) * 3); g.translate(x, y); g.scale(z, z);
      g.beginPath(); g.arc(0, 0, 25, 0, TAU); g.fillStyle = "#35b06a"; g.fill(); g.lineWidth = 4; g.strokeStyle = "#3b2519"; g.stroke();
      g.lineWidth = 7; g.lineCap = g.lineJoin = "round"; g.strokeStyle = "#fff"; g.beginPath(); g.moveTo(-11, 1); g.lineTo(-3, 10); g.lineTo(12, -9); g.stroke();
      g.restore();
      for (let i = 0; i < 6; i++) { const r = 34 + t * 60, w = i * TAU / 6 + .3; star(x + Math.cos(w) * r, y + Math.sin(w) * r, 12, clamp(1 - t), true); }
    }
  }

  return {
    build, step, under, over, shine,
    /** 손님이 길을 걸어와 문 앞에 선다 */
    async come() { await go("guest", ROAD, 230); stand("guest", { up: true }); },
    async knock() { stand("guest", { up: true, knock: now() }); await wait(1.44); stand("guest", { up: true, far: 0 }); },
    /** 프리즘이 문 안쪽으로 나간다 */
    async meet() { await go("prism", HALL, 275); stand("prism", { left: true }); },
    /** 손님이 한 걸음 물러서면 빛으로 살핀다 */
    async scan() { await go("guest", STEP, 150); stand("guest"); await wait(.25); light = now(); await wait(SCAN); light = null; tick = now(); stand("prism", { left: true, set: "hello" }); await wait(.9); },
    async open(v) { want = v ? 1 : 0; await wait(.6); },
    /** 손님이 들어와 아틀라스의 책상 앞에 선다. 문은 지나간 뒤에 닫힌다 */
    async enter() { const done = go("guest", LOBBY, 215); await wait(1.3); want = 0; await done; stand("guest", { up: true, far: 0 }); },
    /** 손님이 왔던 길로 돌아간다. 문 앞에 거의 다 왔을 때 문이 열린다 */
    async leave() {
      stand("prism", { left: true });
      const done = go("guest", back(LOBBY), 215); await wait(length(LOBBY) / 215 - 1.4); want = 1; stand("prism", { left: true, set: "hello" });
      await done; want = 0;
      go("guest", [LOBBY[0], ...back(ROAD.slice(0, -2))], 230).then(() => drop("guest"));
      await wait(.9);
    },
    async home() { await go("prism", back(HALL), 250); drop("prism"); },
  };
}
