// 첫 화면의 예시 이야기. 실제 실행 기록이 아니며, 화면에도 예시라고 적는다.
// 일이 없는 냥이는 쉬러 다녀온다. 독과 큐브는 랙 장비, 프롬프트와 루페는 자판기, 스카우트와 이지스는 프리즘의 방 입구로 흩어진다. 일을 맡을 때가 가까운 냥이는 자리를 지킨다
// 네오에게는 일을 맡은 냥이만 한 번에 한 마리씩 간다
// 페이지를 열면 끊기지 않고 이어지는 장면이 하나 있다. 액세스가 연못가를 걷는다 → 손님이 길을 걸어와 문을 두드린다 → 프리즘이 나가 살펴보고 문을 열어 준다
// → 손님이 등을 보이며 들어오면 이지스가 네오에게 다녀온다 → 손님이 일을 맡기고 돌아서면 낮잠 고양이가 깨어 이지스를 뛰어넘고 담을 넘는다. 잠시 쉬었다가 처음부터 다시 한다
// 아레나는 손님이 없을 때 로비를 가로질러 소파에 다녀온다. 로비는 좁아서 손님, 아레나, 랙으로 가는 냥이가 한쪽씩 차례로 지나간다
// 새 일이 온다 → 아르콘이 맡긴다(금색) → 네오에게 지식을 받는다(하늘색) → 제자리에서 일한다 → 아르콘에게 보여 준다(통과 또는 다시) → 배운 것을 네오의 위키에 적는다
import { WORDS as w } from "../js/words.js";

const EVERY = 7.5, MOST = 3, REST = 13;  // 새 일이 오는 간격(초), 한꺼번에 하는 일의 수, 장면이 끝난 뒤 다시 시작할 때까지(초)

/** tell(문장, 냥이): 한 줄 설명을 바꾼다. onChange(일 목록): 지휘판을 다시 그린다 */
export function createStory({ paint, jobs, names, pages, tell, onChange }) {
  const list = [];  // 지금 하는 일과 방금 끝난 일
  const queue = [...jobs], kept = new Set();  // 기다리는 일의 차례, 장면에 나갈 차례라 일을 맡기지 않는 냥이
  let lane = null;  // 지금 로비를 쓰는 쪽: guest 또는 arena
  let turn = 0, next = 0, hush = 0, steady = false;  // 다음 일의 번호와 그 일이 오는 때, 장면의 한 줄 설명을 이때까지 남겨 둔다, 이지스가 나설 길을 비워 두는 중인가
  const busy = (cat) => list.some((x) => x.cat === cat && !x.done), free = (cat) => !busy(cat) && !kept.has(cat) && !paint.acting(cat);
  /** 차례가 된 일을 꺼내고 줄의 끝에 다시 세운다. cat을 주면 그 냥이의 일을 꺼낸다 */
  function take(cat) {
    const at = queue.findIndex((x) => cat ? x.cat === cat : free(x.cat) && !(steady && paint.walkers.includes(x.cat))), [job] = queue.splice(at, 1);
    queue.push(job);
    return { ...job, no: turn++ };
  }
  const note = (text, cat) => { if (paint.clock >= hush) tell(text, cat); };
  const scene = (text) => { hush = paint.clock + 2.2; tell(text); };
  const step = (job, what) => { job.step = what; onChange(list); };

  /** cue를 주면 지식을 받으러 가기 전에 그 신호를 기다린다 */
  async function run(job, cue) {
    const { cat } = job, name = names[cat], key = `job${job.no}`;
    list.unshift(job); step(job, w.fresh);
    note(w.came(job.ask), "archon");
    paint.flash("atlas", w.bell, 2.6);
    await paint.arrive();
    paint.note(key, 0);
    await paint.wait(.5);

    step(job, w.given); paint.note(key, 1);
    note(w.order(name), cat);
    await paint.order(cat); await paint.wait(.6); await cue;

    step(job, w.reading);
    note(w.read(name), cat);
    await paint.give(cat);

    step(job, job.doing); paint.say(cat, "work", job.doing);
    note(`${name}: ${job.doing}`, cat);
    await paint.wait(5);

    step(job, w.showing); paint.say(cat, "rest"); paint.note(key, 2);
    note(w.show(name), "archon");
    if (job.no % 4 === 2) {  // 네 번에 한 번은 돌려보낸다
      await paint.show(cat, false); paint.flash("archon", w.again, 2.6); await paint.wait(1.1); await paint.back(cat);
      step(job, w.fixing); paint.note(key, 1, "stuck"); paint.say(cat, "stuck", w.retry);
      note(w.back(name), cat);
      await paint.wait(2.4);
      paint.say(cat, "work", job.again); paint.note(key, 1);
      await paint.wait(3.4);
      paint.say(cat, "rest"); paint.note(key, 2);
      note(w.reshow(name), "archon");
    }
    await paint.show(cat, true);
    step(job, w.passed); paint.note(key, 3, "done"); paint.flash("archon", w.pass, 2.2, "#d3f3d9"); paint.cheer(cat);
    note(w.learn, "neo");
    await paint.wait(1.2);
    const fresh = await paint.learn(cat, job.page), title = pages[job.page].title;
    job.done = true; step(job, w.done);
    note(fresh ? w.wrote(title) : w.rewrote(title), "neo");
    paint.hop("neo");
    await paint.wait(6);
    paint.note(key, null);
    while (list.filter((x) => x.done).length > 3) list.splice(list.findLastIndex((x) => x.done), 1);
    onChange(list);
  }

  /** 네오에게 지식을 받으러 가야 할 때까지 적어도 몇 초가 남았는가. 일하는 중이면 0 */
  function spare(cat) {
    if (!free(cat)) return 0;
    return next - paint.clock + EVERY * (queue.filter((x) => !kept.has(x.cat)).findIndex((x) => x.cat === cat) - 1) + 4;  // 손님이 일을 하나 들고 오면 한 차례 빨라진다
  }
  async function browse() {
    const from = Object.fromEntries(paint.walkers.map((id, i) => [id, i / 9]));  // 이때부터 다시 나설 수 있다. 다녀오면 한동안 자리에서 쉰다
    for (let n = 9;; await paint.wait(.4)) {
      const stay = 3 + n % 3 * 1.5, ready = paint.walkers.filter((id) => from[id] < paint.clock && spare(id) > paint.outing(id, stay)).sort((a, b) => from[a] - from[b]);
      const gone = ready.find((id) => paint.browse(id, stay, lane && "rack"));
      if (gone) { from[gone] = paint.clock + paint.outing(gone, stay) + 16; n++; }
    }
  }

  /** 손님이 다녀가는 장면. 끝나기 전에 낮잠 고양이의 산책이 이어진다 */
  async function guest() {
    const { visit } = paint;
    while (!free("prism") || !free("aegis")) await paint.wait(.5);
    kept.add("prism").add("aegis");
    await paint.book(true);
    while (lane) await paint.wait(.2);  // 로비를 지나던 아레나를 먼저 보낸다
    lane = "guest";
    steady = true;
    const here = visit.come(paint.edge);
    scene(w.coming);
    await paint.wait(visit.slack);
    const met = visit.meet();
    await paint.wait(1); paint.hop("access"); scene(w.meet);
    await here;
    paint.say("guest", "rest", w.knock); scene(w.knocks);
    await visit.knock();
    paint.flash("prism", w.who, 1.2);
    await met; paint.say("guest", "rest");
    let turned;
    run(take("aegis"), new Promise((then) => { turned = then; }));  // 손님이 들어올 때쯤 이지스가 나설 준비를 마친다
    scene(w.scan);
    await visit.scan();
    paint.flash("prism", w.welcome, 2); paint.hop("prism"); scene(w.open);
    await visit.open(true);
    const inside = visit.enter();
    await paint.wait(.8); turned(); steady = false;  // 손님이 등을 보이면 이지스가 나선다
    await paint.wait(1.2); paint.flash("snap", w.snap, 1.6); paint.hop("snap");
    await inside;
    const job = take();
    paint.say("guest", "rest", job.ask); scene(w.brings);
    await paint.wait(1.5); paint.say("guest", "rest");
    run(job);
    const gone = visit.leave();
    await paint.wait(.5);
    const walk = walkies();
    await paint.wait(1.1); paint.flash("prism", w.bye, 2.4);
    await gone;
    await visit.home();
    lane = null;
    kept.delete("prism");
    await walk;
    kept.delete("aegis");
  }
  /** 낮잠 고양이가 담을 넘어 산책을 다녀오는 장면. 이지스의 머리 위로 뛰므로 이지스가 돌아와 앉은 다음에 뛴다 */
  async function walkies() {
    const { nap } = paint;
    paint.flash("sleeper", w.yawn, 1.6); scene(w.wakes);
    await nap.wake();
    while (paint.where("aegis").away) await paint.wait(.1);
    const over = nap.hop();
    await paint.wait(.35); paint.flash("aegis", w.yikes, 1.7); paint.hop("aegis");
    await over;
    scene(w.strolls);
    await nap.stroll();
    paint.flash("archon", w.huh, 1.6);
    await paint.wait(1);
    await nap.pass();
    paint.book(false); scene(w.leaps);
    await nap.leap();
    await nap.roam();
    await paint.wait(3);  // 건물을 한 바퀴 도는 동안
    scene(w.naps);
    await nap.back();
    paint.hop("sleeper");
  }
  /** 액세스는 손님과 상관없이 연못가를 거닌다 */
  async function pond() {
    for (;;) {
      while (!free("access")) await paint.wait(1);
      kept.add("access");
      await paint.pond.walk(() => paint.flash("access", w.koi, 1.6));
      kept.delete("access");
      await paint.wait(12);
    }
  }
  /** 아레나는 손님이 없을 때 나서서 소파에 앉아 쉬다 온다 */
  async function patrol() {
    const { arena } = paint;
    const shut = () => lane || !paint.idle("rack"), clear = async () => { while (shut()) await paint.wait(.3); };  // 로비가 빌 때까지
    const cross = async (walk) => { while (shut()) await paint.wait(.3); lane = "arena"; await walk(); lane = null; };  // 비었는지 보는 것과 차지하는 것 사이에 기다리지 않는다
    for (;; await paint.wait(14)) {
      while (!free("arena") || lane) await paint.wait(.5);
      kept.add("arena");
      paint.flash("arena", w.whistle, 1.4); paint.hop("arena"); await paint.wait(1);
      note(w.patrol, "arena");
      await arena.out();
      await cross(arena.cross);
      await arena.sit();
      paint.flash("arena", w.half, 2); note(w.sofa, "arena");
      await paint.wait(9); await clear();  // 로비에 누가 있으면 소파에서 더 쉰다
      await arena.rise();
      await cross(arena.uncross);
      await arena.home();
      kept.delete("arena");
    }
  }
  async function scenes() { for (;; await paint.wait(REST)) await guest(); }

  return {
    async start() {
      next = paint.clock + .6; pond(); patrol();
      await paint.wait(.3); scenes(); browse();
      await paint.wait(.3);
      for (let first = true;; first = false) {
        if (list.filter((x) => !x.done).length < MOST - kept.has("aegis")) run(take());  // 장면에서도 일이 온다
        const rest = first ? 5 : EVERY;
        next = paint.clock + rest;
        await paint.wait(rest);
      }
    },
  };
}
