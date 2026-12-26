// 첫 화면의 예시 이야기. 실제 실행 기록이 아니며, 화면에도 예시라고 적는다.
// 일이 없는 냥이 둘은 늘 서재의 책장에 다녀온다. 일을 맡을 때가 가까운 냥이는 자리를 지킨다
// 새 일 말고도 두 장면이 번갈아 나온다. 하나는 손님이다. 손님이 길을 걸어와 문을 두드린다. 프리즘이 나가 살펴보고 문을 열어 주면, 손님이 아틀라스에게 일을 맡기고 돌아간다. 또 하나는 담을 넘어 산책을 다녀오는 낮잠 고양이다
// 새 일이 온다 → 아르콘이 맡긴다(금색) → 네오에게 지식을 받는다(하늘색) → 제자리에서 일한다 → 아르콘에게 보여 준다(통과 또는 다시) → 배운 것을 네오의 위키에 적는다
import { WORDS as w } from "../js/words.js";

const EVERY = 7.5, MOST = 3, REST = 9;  // 새 일이 오는 간격(초), 한꺼번에 하는 일의 수, 한 장면이 끝난 뒤 다음 장면까지(초)

/** tell(문장, 냥이): 한 줄 설명을 바꾼다. onChange(일 목록): 지휘판을 다시 그린다 */
export function createStory({ paint, jobs, names, pages, tell, onChange }) {
  const list = [];  // 지금 하는 일과 방금 끝난 일
  let turn = 0, next = 0, brings = 0;  // 다음 일의 번호와 그 일이 오는 때, 손님이 들고 오는 일의 수
  const take = () => ({ ...jobs[turn % jobs.length], no: turn++ });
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
    return next - paint.clock + EVERY * (jobs.findIndex((_, i) => jobs[(turn + i) % jobs.length].cat === cat) - brings) + 4;
  }
  async function browse() {
    const went = Object.fromEntries(paint.walkers.map((id, i) => [id, i]));  // 다녀온 지 오래된 냥이부터
    for (let n = 9;; await paint.wait(.4)) {
      const stay = 3 + n % 3 * 1.5, ready = paint.walkers.filter((id) => spare(id) > paint.outing(id, stay)).sort((a, b) => went[a] - went[b]);
      const gone = ready.find((id) => paint.browse(id, stay));
      if (gone) went[gone] = n++;
    }
  }

  /** 손님이 다녀가는 장면. 프리즘이 곧 일을 맡을 때는 기다린다 */
  async function guest() {
    const { visit } = paint;
    while (spare("prism") < 35) await paint.wait(1);
    brings = 1;
    await paint.book("all");
    const here = visit.come();
    tell(w.coming);
    await paint.wait(2.4);
    const met = visit.meet();
    tell(w.meet);
    await paint.wait(2.2); paint.hop("access");
    await here;
    paint.say("guest", "rest", w.knock); tell(w.knocks);
    await visit.knock();
    paint.flash("prism", w.who, 1.6);
    await met; await paint.wait(.3); paint.say("guest", "rest");
    tell(w.scan);
    await visit.scan();
    paint.flash("prism", w.welcome, 2.2); paint.hop("prism"); tell(w.open);
    await visit.open(true);
    const inside = visit.enter();
    await paint.wait(2.4); paint.flash("snap", w.snap, 1.6); paint.hop("snap");
    await inside;
    const job = take(); brings = 0;
    paint.say("guest", "rest", job.ask); tell(w.brings);
    await paint.wait(2.2); paint.say("guest", "rest");
    run(job);
    await paint.wait(1.8);
    const gone = visit.leave();
    await paint.wait(1.6); paint.flash("prism", w.bye, 2.4);
    await gone;
    await visit.home();
    paint.book(null);
  }
  /** 낮잠 고양이가 담을 넘어 산책을 다녀오는 장면. 이지스의 머리 위로 뛰므로 이지스가 자리에 있을 때 한다 */
  async function walkies() {
    const { nap } = paint;
    while (spare("aegis") < 12) await paint.wait(1);
    await paint.book("aegis");
    paint.flash("sleeper", w.yawn, 1.6); tell(w.wakes);
    await nap.wake();
    const over = nap.hop();
    await paint.wait(.35); paint.flash("aegis", w.yikes, 1.7); paint.hop("aegis");
    await over;
    tell(w.strolls);
    await nap.stroll();
    paint.flash("archon", w.huh, 1.6);
    await paint.wait(1.5);
    await nap.pass();
    paint.book(null); tell(w.leaps);
    await nap.leap();
    await nap.roam();
    await paint.wait(5);  // 건물을 한 바퀴 도는 동안
    tell(w.naps);
    await nap.back();
    paint.hop("sleeper");
  }
  async function scenes() { for (;;) for (const scene of [guest, walkies]) { await scene(); await paint.wait(REST); } }

  return {
    async start() {
      next = paint.clock + .6; scenes(); browse();
      await paint.wait(.6);
      for (;;) {
        while (paint.acting("prism") && jobs[turn % jobs.length].cat === "prism") await paint.wait(1);  // 문에 나가 있는 동안에는 일을 맡기지 않는다
        if (list.filter((x) => !x.done).length < MOST) run(take());
        const rest = turn === 1 ? 5 : EVERY;
        next = paint.clock + rest;
        await paint.wait(rest);
      }
    },
  };
}
