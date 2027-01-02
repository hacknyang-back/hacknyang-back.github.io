// 움직이는 사무실과 찾기가 쓰는 한국어. 냥이 이름과 일의 내용은 tools/build.py가 content/에서 가져와 이 뒤에 붙인다.
import { TALK, WORDS } from "../words.js";
const has = (word) => { const c = word.charCodeAt(word.length - 1) - 0xac00; return c >= 0 && c < 11172 && c % 28 > 0; };  // 받침이 있는가
const ga = (word) => word + (has(word) ? "이" : "가");

Object.assign(WORDS, {
  pause: "멈추기", play: "움직이기",
  bell: "새 일이 왔어요", again: "여기를 다시 볼까요?", retry: "다시 볼게요", pass: "통과!",
  fresh: "새 일", given: "일을 맡음", reading: "지식을 받는 중", showing: "아르콘에게 보여 주는 중", fixing: "고치는 중", passed: "통과", done: "끝",
  came: (ask) => `새 일이 왔어요. “${ask}”`,
  order: (name) => `아르콘이 ${name}에게 일을 맡겨요`,
  read: (name) => `${ga(name)} 네오에게 지식을 받아요`,
  show: (name) => `${ga(name)} 결과를 아르콘에게 보여 줘요`,
  back: (name) => `돌려받았어요. ${ga(name)} 다시 살펴봐요`,
  reshow: (name) => `${ga(name)} 고친 결과를 다시 보여 줘요`,
  learn: "통과했어요. 배운 것을 네오의 위키에 적어요",
  wrote: (title) => `위키에 새 쪽이 생겼어요. “${title}”`,
  rewrote: (title) => `위키의 쪽을 고쳐 적었어요. “${title}”`,
  knock: "똑똑", who: "나가요!", welcome: "어서 오세요!", snap: "찰칵!", bye: "또 오세요!",
  coming: "손님이 길을 따라 걸어와요",
  meet: "프리즘이 문 앞으로 마중을 나가요",
  knocks: "똑똑, 손님이 문을 두드려요",
  scan: "프리즘이 무지갯빛으로 누구인지 살펴봐요",
  open: "확인했어요. 프리즘이 문을 열어 줘요",
  brings: "손님이 아틀라스에게 일을 맡겨요",
  yawn: "흐아암", yikes: "깜짝이야!", huh: "응?", koi: "잉어다!",
  whistle: "삐익!", half: "하프타임!",
  patrol: "아레나가 호루라기를 불고 사무실을 한 바퀴 돌아요",
  sofa: "아레나가 소파에서 한숨 돌려요",
  wakes: "낮잠 자던 고양이가 기지개를 켜요",
  strolls: "아르콘 앞을 아무렇지 않게 지나가요",
  leaps: "담을 훌쩍 넘어 산책을 나가요",
  naps: "산책을 마치고 다시 낮잠을 자러 왔어요",
  none: (q) => `‘${q}’에 맞는 냥이를 찾지 못했어요. 다른 말로 찾거나 아래 카드에서 둘러보세요.`,
  count: (n) => n ? `냥이 ${n}마리를 찾았어요` : "맞는 냥이가 없어요",
});
