// 연못가를 거니는 액세스. 열쇠를 들고 연못 둘레를 걷다가 잉어를 구경하고, 서버가 있는 제자리로 돌아온다.
// 언제 나설지는 story.js가 정하고, 여기에는 길이 있다. 좌표는 모두 바탕 그림의 점이다.
const ME = "access", HOME = [962, 1437], PACE = 112;
const NORTH = [HOME, [925, 1385], [872, 1362], [806, 1350]];  // 갈대 옆, 연못의 위쪽
const SOUTH = [HOME, [956, 1476], [930, 1506]];  // 연못의 오른쪽. 더 내려가면 이름이 화면 아래의 설명에 가린다

export function createPond({ act, wait }) {
  const { go, stand, drop } = act;
  /** 한쪽 끝까지 가서 잉어를 보고 제자리로 돌아온다. look은 잉어를 볼 때 한 번 부른다 */
  async function stroll(way, look) {
    await go(ME, way, PACE);
    stand(ME, { left: true, far: 0 }); await wait(.4); look?.(); await wait(1.5);
    await go(ME, [...way].reverse(), PACE);
  }
  return {
    /** 위쪽과 오른쪽을 차례로 다녀온다 */
    async walk(look) { await stroll(NORTH, look); await stroll(SOUTH); drop(ME); },
  };
}
