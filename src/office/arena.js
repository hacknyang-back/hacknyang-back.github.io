// 사무실을 도는 아레나. 작은 방 옆의 제자리에서 나서서 로비를 가로질러 소파에 앉아 쉬고, 온 길로 돌아온다.
// 언제 나설지는 story.js가 정하고, 여기에는 길이 있다. 좌표는 모두 바탕 그림의 점이다.
// 로비(CROSS)는 손님과 프리즘, 랙으로 가는 냥이도 지나는 곳이라 한 번에 한쪽만 지나간다. 그 차례도 story.js가 정한다.
const ME = "arena", HOME = [2262, 1532], PACE = 150;
const OUT = [HOME, [2200, 1465], [2080, 1448]];  // 로비 앞까지
const CROSS = [[2080, 1448], [1965, 1422], [1855, 1345], [1800, 1235], [1715, 1155], [1610, 1065], [1540, 990], [1470, 980], [1375, 965]];  // 화분 뒤, 아틀라스의 책상 앞, 레스큐의 책상 뒤
const ROOM = [[1375, 965], [1280, 930], [1180, 905], [1070, 905], [965, 902]];  // 마에스트로의 뒤를 돌아 소파 앞까지
const SOFA = [868, 872], HOP = { high: 46, secs: .5, sets: ["front", "front"] };
const back = (way) => [...way].reverse();

export function createArena({ act, wait }) {
  const { go, stand, jump, drop } = act;
  return {
    /** 로비 앞까지 나와서 둘러본다 */
    async out() { await go(ME, OUT, PACE); stand(ME, { left: true }); await wait(.8); stand(ME); },
    async cross() { await go(ME, CROSS, PACE); },
    /** 소파로 가서 뛰어올라 앉는다 */
    async sit() { await go(ME, ROOM, PACE); await jump(ME, SOFA, { ...HOP, left: true, end: { set: "sit", left: false, far: 0 } }); },
    /** 소파에서 내려와 로비 앞까지 돌아온다 */
    async rise() { await jump(ME, ROOM.at(-1), HOP); await wait(.3); await go(ME, back(ROOM), PACE); stand(ME); },
    async uncross() { await go(ME, back(CROSS), PACE); },
    async home() { await go(ME, back(OUT), PACE); stand(ME); await wait(.5); drop(ME); },
  };
}
