// 움직이는 사무실과 찾기가 쓰는 말. 어느 언어인지는 페이지의 lang에서 읽는다. 냥이 이름과 일의 내용은 office/data.js에 있다.
const has = (word) => { const c = word.charCodeAt(word.length - 1) - 0xac00; return c >= 0 && c < 11172 && c % 28 > 0; };  // 받침이 있는가
const ga = (word) => word + (has(word) ? "이" : "가");

const KO = {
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
  none: (q) => `‘${q}’에 맞는 냥이를 찾지 못했어요. 다른 말로 찾거나 아래 카드에서 둘러보세요.`,
  count: (n) => n ? `냥이 ${n}마리를 찾았어요` : "맞는 냥이가 없어요",
};
const EN = {
  pause: "Pause", play: "Play",
  bell: "New job!", again: "Take another look?", retry: "I'll check again", pass: "Passed!",
  fresh: "New", given: "Assigned", reading: "Asking Neo", showing: "Showing Archon", fixing: "Fixing", passed: "Passed", done: "Done",
  came: (ask) => `New job: “${ask}”`,
  order: (name) => `Archon gives the job to ${name}`,
  read: (name) => `${name} gets knowledge from Neo`,
  show: (name) => `${name} shows Archon the result`,
  back: (name) => `Sent back. ${name} takes another look`,
  reshow: (name) => `${name} shows the fixed result`,
  learn: "Passed. The lesson goes into Neo's wiki",
  wrote: (title) => `New wiki page: “${title}”`,
  rewrote: (title) => `Wiki updated: “${title}”`,
  none: (q) => `No cat matches “${q}”. Try another word or look through the cards below.`,
  count: (n) => n ? `${n} ${n === 1 ? "cat" : "cats"} found` : "No cat found",
};
export const LANG = document.documentElement.lang === "en" ? "en" : "ko", WORDS = { ko: KO, en: EN }[LANG];
