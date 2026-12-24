// 냥이의 자리표. part는 바탕 그림에서의 조각 이름(parts.js)이다.
// 새 그림으로 바꾸려면 그림 파일을 src/office/에 넣고 그 냥이에 skin만 적는다. 다른 코드는 고치지 않는다.
//   skin: { src: "neo.webp", foot: [1767, 1000], tall: 250 }   발끝이 설 곳(2336×1752 그림의 점)과 키
export const CATS = {
  archon: { part: "archon", core: true },
  neo: { part: "neo", core: true },
  prompt: { part: "prompt", walks: true },
  dock: { part: "dock", walks: true },
  cube: { part: "cube", walks: true },
  scout: { part: "scout", walks: true },
  aegis: { part: "aegis", walks: true },
  loupe: { part: "loupe", walks: true },
  rescue: { part: "scarf" },
  sentinel: { part: "white" },
  vault: { part: "gold" },
  snap: { part: "camera" },
  atlas: { part: "phone" },
  access: { part: "wave" },
  maestro: { part: "towerL", nap: true },
  trace: { part: "rug", nap: true },
};
