// 움직이는 사무실과 찾기가 쓰는 영어. 냥이 이름과 일의 내용은 tools/build.py가 content/에서 가져와 이 뒤에 붙인다.
import { TALK, WORDS } from "../words.js";

Object.assign(WORDS, {
  small: "a an and are do for from how i in is it me my of on or the to want with",  // 찾을 때 건너뛰는 낱말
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
  knock: "Knock knock", who: "Coming!", welcome: "Welcome!", snap: "Click!", bye: "See you!",
  coming: "A visitor is coming down the road",
  meet: "Prism heads to the front door",
  knocks: "Knock knock. A visitor is at the door",
  scan: "Prism checks the visitor with rainbow light",
  open: "All clear. Prism opens the door",
  brings: "The visitor gives Atlas a job",
  yawn: "Yaaawn", yikes: "Whoa!", huh: "Huh?", koi: "Koi!",
  wakes: "The napping cat wakes up and stretches",
  strolls: "It strolls right past Archon",
  leaps: "It leaps over the wall for a walk",
  naps: "The walk is over. Time for another nap",
  none: (q) => `No cat matches “${q}”. Try another word or look through the cards below.`,
  count: (n) => n ? `${n} ${n === 1 ? "cat" : "cats"} found` : "No cat found",
});
