// 낮잠 고양이의 산책: 깨어나 기지개를 켜고, 이지스를 뛰어넘고, 아르콘 앞을 지나가서 담을 넘는다. 건물을 한 바퀴 돌아 이지스 뒤의 덤불에서 나오면 다시 잔다.
// 무엇을 언제 할지는 story.js가 정하고, 여기에는 길과 고양이를 가리는 나무와 덤불이 있다. 좌표는 모두 바탕 그림의 점이다.
import { length } from "./walk.js";
import { WALK } from "./walk-parts.js";

const { cover: COVER } = WALK, ME = "sleeper";
const TOWER = [1003, 557], ROOM = [1345, 614];  // 캣타워의 방석, 이지스를 넘어 내려앉는 아르콘의 방
const FRONT = [ROOM, [1430, 668], [1545, 702], [1600, 704]];  // 아르콘의 단 앞까지
const SIDE = [[1600, 704], [1692, 706], [1772, 640], [1860, 574], [1915, 532]];  // 진행판 옆 담 밑까지
const LAWN = [2180, 338], TREE = [LAWN, [2246, 430], [2318, 610]];  // 담 너머 잔디, 나무 뒤로 돌아가는 길
const BUSH = [[1138, 590], [1138, 424]];  // 이지스 뒤의 덤불에서 고개를 내미는 자리

export function createNap({ act, wait, clear }) {
  const { go, stand, jump, press } = act, cuts = {};
  let behind = null, hidden = false;  // 지금 앞을 가리는 것: tree 또는 bush

  /** 담 밖의 고양이 앞에 다시 덮을 나무와 덤불(아래로 이어진 담까지)을 바탕 그림에서 오려 둔다 */
  function build(cut, copy) {
    for (const [name, a] of Object.entries(COVER)) {
      const x = a.filter((_, i) => !(i & 1)), y = a.filter((_, i) => i & 1), [one, q] = cut([Math.min(...x), Math.min(...y), Math.max(...x), Math.max(...y)], 2), p = new Path2D();
      for (let j = 0; j < a.length; j += 2) p.lineTo(a[j], a[j + 1]);
      p.closePath(); q.clip(p); copy(q, [one.x, one.y, one.w, one.h]); clear(q, one); cuts[name] = one;
    }
  }
  return {
    build,
    over(p, put) { if (p.id === ME && behind && !(p.u > .3)) put(cuts[behind]); },
    get hidden() { return hidden; },
    /** 캣타워에서 기지개를 켠다 */
    async wake() { stand(ME, { set: "stretch" }, TOWER); press(ME, .42, 0, .3); await wait(1.7); stand(ME); await wait(.6); press(ME, 0, .2, .2); await wait(.26); press(ME, 0, 0, 1); },
    /** 이지스의 머리 위로 뛰어 아르콘의 방에 내려앉는다 */
    async hop() { await jump(ME, ROOM, { high: 178, secs: .95, sets: ["land", "land"] }); await wait(.5); },
    async stroll() { await go(ME, FRONT, 150); },
    async pass() { await go(ME, SIDE, 165); stand(ME, { up: true }); await wait(.3); },
    /** 몸을 웅크렸다가 담을 넘어 잔디에 내려앉는다 */
    async leap() {
      stand(ME, { set: "crouch" }); await wait(.45); stand(ME, { set: "crouch", wiggle: true }); await wait(.65);
      await jump(ME, LAWN, { high: 150, secs: 1.05, sets: ["leap", "land"] }); await wait(.7);
    },
    /** 나무 뒤로 사라진다 */
    async roam() { behind = "tree"; await go(ME, TREE, 150); hidden = true; },
    /** 덤불에서 고개를 내밀었다가 방석으로 뛰어올라 다시 잔다 */
    async back() {
      behind = "bush"; hidden = false;
      go(ME, BUSH, 260); await wait(length(BUSH) / 260); stand(ME, {}, BUSH[1]); await wait(1.5);
      press(ME, 0, .16, .16); await wait(.2);
      await jump(ME, TOWER, { high: 160, secs: .9, sets: ["land", "land"], left: true }); behind = null;
      await wait(.9); press(ME, 0, .45, .22); await wait(.22); act.drop(ME);
    },
  };
}
