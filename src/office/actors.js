// 자리를 떠나 장면을 연기하는 고양이: 문에 오는 손님, 마중 나가는 프리즘, 담을 넘는 낮잠 고양이, 연못가를 걷는 액세스, 사무실을 도는 아레나.
// 여기에는 걷기, 서기, 뛰어넘기, 몸을 낮추기만 있다. 어디로 언제 가는지는 visit.js, nap.js, pond.js, arena.js가 정한다.
import { along, length } from "./walk.js";
import { WALK } from "./walk-parts.js";

const clamp = (v) => Math.min(1, Math.max(0, v)), mix = (a, b, u) => a + (b - a) * u;

/** halted(id): 지금 멈춰 세울 고양이인가 */
export function createActors(now, halted) {
  const cast = {};
  const at = (id) => { const p = pose(id); return [p.x, p.y]; };
  /** 길을 끝까지 걷는다. 다 걸으면 끝나는 약속을 준다 */
  const go = (id, way, v) => new Promise((then) => { cast[id] = { far: 0, ...cast[id], id, way, s: 0, v, look: null, leap: null, then }; });
  /** 멈춰 서서 한쪽을 본다. far는 걷는 그림 가운데 몇째 장인지, set은 걷는 그림 말고 따로 정한 모습 */
  const stand = (id, look, spot) => { const way = spot ? [spot, spot] : null; cast[id] = { far: 0, s: 0, ...cast[id], id, ...way && { way, s: 0 }, v: 0, leap: null, look: { left: false, up: false, far: 26, ...look } }; };
  /** 지금 자리에서 to까지 뛴다. sets는 오를 때와 내릴 때의 모습, end는 내려앉은 뒤의 모습. 내려앉으면 몸이 살짝 눌린다 */
  const jump = (id, to, { high, secs, sets, left = false, end }) => new Promise((then) => { Object.assign(cast[id], { v: 0, leap: { from: at(id), to, high, secs, sets, left, end, since: now() }, then }); });
  /** 몸을 눌렀다 편다. 0이면 그대로, .3이면 키가 7할 */
  const press = (id, from, to, secs) => { cast[id].flat = { from, to, secs, since: now() }; };

  function pose(id) {
    const a = cast[id], flat = a.flat ? mix(a.flat.from, a.flat.to, clamp((now() - a.flat.since) / a.flat.secs)) : 0;
    if (a.leap) {
      const { from, to, high, secs, sets, left, since } = a.leap, u = clamp((now() - since) / secs);
      return { id, x: mix(from[0], to[0], u), y: mix(from[1], to[1], u), lift: 4 * high * u * (1 - u), left, up: false, set: sets[u < .5 ? 0 : 1], far: 0, flat, u, lean: (left ? -1 : 1) * mix(-.1, .12, u) };
    }
    const p = along(a.way, a.s);
    if (!a.look) return { ...p, id, up: p.up && "back" in WALK.cats[id], far: a.far, flat };  // 프리즘과 액세스는 앞모습 그림만 있다
    const { knock, wiggle, ...look } = a.look, tap = knock && (now() - knock) % .72 < .5 && (now() - knock) % .24 < .12;
    return { ...p, id, ...look, far: knock && !tap ? 78 : look.far, flat, x: p.x + (wiggle ? Math.sin(now() * 34) * 2.2 : 0) };
  }
  function step(dt) {
    for (const a of Object.values(cast)) {
      if (halted(a.id)) continue;
      if (a.leap) {
        if (now() - a.leap.since < a.leap.secs) continue;
        const { to, left, end } = a.leap, { then } = a;
        stand(a.id, { left, ...end }, to); press(a.id, .24, 0, .26); then();
      } else if (a.v) {
        a.s += a.v * dt; a.far += a.v * dt;
        if (a.s < length(a.way)) continue;
        a.s = length(a.way); a.v = 0;
        const { left, up } = pose(a.id);
        a.look = { left, up, far: 26 }; a.then();
      }
    }
  }
  return { go, stand, jump, press, pose, step, out: (id) => id in cast, drop(id) { delete cast[id]; } };
}
