// 첫 화면의 예시 이야기. 실제 실행 기록이 아니며, 화면에도 예시라고 적는다.
// 일이 없는 냥이 둘은 늘 서재의 책장에 다녀온다. 일을 맡을 때가 가까운 냥이는 자리를 지킨다
// 새 일이 온다 → 아르콘이 맡긴다(금색) → 네오에게 지식을 받는다(하늘색) → 제자리에서 일한다 → 아르콘에게 보여 준다(통과 또는 다시) → 배운 것을 네오의 위키에 적는다
import { WORDS as w } from "../js/words.js";

const EVERY = 7.5, MOST = 3;  // 새 일이 오는 간격(초), 한꺼번에 하는 일의 수

/** tell(문장, 냥이): 한 줄 설명을 바꾼다. onChange(일 목록): 지휘판을 다시 그린다 */
export function createStory({ paint, jobs, names, pages, tell, onChange }) {
  const list = [];  // 지금 하는 일과 방금 끝난 일
  let turn = 0, next = 0;  // 다음 일의 번호와 그 일이 오는 때
  const step = (job, what) => { job.step = what; onChange(list); };

  async function run(job) {
    const { cat } = job, name = names[cat], key = `job${job.no}`;
    list.unshift(job); step(job, w.fresh);
    tell(w.came(job.ask), "archon");
    paint.flash("atlas", w.bell, 2.6);
    await paint.arrive();
    paint.note(key, 0);
    await paint.wait(.5);

    step(job, w.given); paint.note(key, 1);
    tell(w.order(name), cat);
    await paint.order(cat); await paint.wait(.6);

    step(job, w.reading);
    tell(w.read(name), cat);
    await paint.give(cat);

    step(job, job.doing); paint.say(cat, "work", job.doing);
    tell(`${name}: ${job.doing}`, cat);
    await paint.wait(5);

    step(job, w.showing); paint.say(cat, "rest"); paint.note(key, 2);
    tell(w.show(name), "archon");
    if (job.no % 4 === 2) {  // 네 번에 한 번은 돌려보낸다
      await paint.show(cat, false); paint.flash("archon", w.again, 2.6); await paint.wait(1.1); await paint.back(cat);
      step(job, w.fixing); paint.note(key, 1, "stuck"); paint.say(cat, "stuck", w.retry);
      tell(w.back(name), cat);
      await paint.wait(2.4);
      paint.say(cat, "work", job.again); paint.note(key, 1);
      await paint.wait(3.4);
      paint.say(cat, "rest"); paint.note(key, 2);
      tell(w.reshow(name), "archon");
    }
    await paint.show(cat, true);
    step(job, w.passed); paint.note(key, 3, "done"); paint.flash("archon", w.pass, 2.2, "#d3f3d9"); paint.cheer(cat);
    tell(w.learn, "neo");
    await paint.wait(1.2);
    const fresh = await paint.learn(cat, job.page), title = pages[job.page].title;
    job.done = true; step(job, w.done);
    tell(fresh ? w.wrote(title) : w.rewrote(title), "neo");
    paint.hop("neo");
    await paint.wait(6);
    paint.note(key, null);
    while (list.filter((x) => x.done).length > 3) list.splice(list.findLastIndex((x) => x.done), 1);
    onChange(list);
  }

  /** 네오에게 지식을 받으러 가야 할 때까지 적어도 몇 초가 남았는가. 일하는 중이면 0 */
  function spare(cat) {
    if (list.some((x) => x.cat === cat && !x.done)) return 0;
    return next - paint.clock + EVERY * jobs.findIndex((_, i) => jobs[(turn + i) % jobs.length].cat === cat) + 4;
  }
  async function browse() {
    const went = Object.fromEntries(paint.walkers.map((id, i) => [id, i]));  // 다녀온 지 오래된 냥이부터
    for (let n = 9;; await paint.wait(.4)) {
      const stay = 3 + n % 3 * 1.5, ready = paint.walkers.filter((id) => spare(id) > paint.outing(id, stay)).sort((a, b) => went[a] - went[b]);
      const gone = ready.find((id) => paint.browse(id, stay));
      if (gone) went[gone] = n++;
    }
  }

  return {
    async start() {
      next = paint.clock + .6; browse();
      await paint.wait(.6);
      for (;;) {
        if (list.filter((x) => !x.done).length < MOST) run({ ...jobs[turn % jobs.length], no: turn++ });
        const rest = turn === 1 ? 5 : EVERY;
        next = paint.clock + rest;
        await paint.wait(rest);
      }
    },
  };
}
