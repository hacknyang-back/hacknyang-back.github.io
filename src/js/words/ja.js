// 움직이는 사무실과 찾기가 쓰는 일본어. 냥이 이름과 일의 내용은 tools/build.py가 content/에서 가져와 이 뒤에 붙인다.
import { TALK, WORDS } from "../words.js";
const quote = (s) => `「${s.replace(/「/g, "『").replace(/」/g, "』")}」`;  // 따옴표 안의 따옴표는 모양이 다르다
// 원어민이 확인하지 않은 번역이다.

Object.assign(WORDS, {
  pause: "停止", play: "再生",
  bell: "新しい仕事です", again: "ここをもう一度見ませんか？", retry: "もう一度見ます", pass: "合格！",
  fresh: "新しい仕事", given: "担当が決定", reading: "知識を受け取り中", showing: "アルコンに見せています", fixing: "直しています", passed: "合格", done: "完了",
  came: (ask) => `新しい仕事${quote(ask)}`,
  order: (name) => `アルコンが${name}に仕事を任せます`,
  read: (name) => `${name}がネオから知識をもらいます`,
  show: (name) => `${name}が結果をアルコンに見せます`,
  back: (name) => `差し戻し。${name}が見直します`,
  reshow: (name) => `${name}が直した結果を見せます`,
  learn: "合格しました。学んだことをネオのウィキに書きます",
  wrote: (title) => `ウィキの新ページ${quote(title)}`,
  rewrote: (title) => `ウィキを書き直し${quote(title)}`,
  knock: "トントン", who: "はーい！", welcome: "いらっしゃい！", snap: "カシャッ！", bye: "またどうぞ！",
  coming: "お客さんが道を歩いてきます",
  meet: "プリズムが玄関へ迎えに行きます",
  knocks: "トントン、お客さんがドアをたたいています",
  scan: "プリズムが虹色の光でだれなのか確かめます",
  open: "確認できました。プリズムがドアを開けます",
  brings: "お客さんがアトラスに仕事を頼みます",
  yawn: "ふわぁ", yikes: "びっくりした！", huh: "ん？", koi: "鯉だ！",
  whistle: "ピーッ！", half: "ハーフタイム！",
  patrol: "アリーナが笛を吹いて、オフィスを見回りに出ます",
  sofa: "アリーナがソファでひと休みします",
  wakes: "昼寝をしていたネコが伸びをしています",
  strolls: "何食わぬ顔でアルコンの前を通ります",
  leaps: "塀をひょいと越えて散歩に出かけます",
  naps: "散歩を終えて、また昼寝に戻りました",
  none: (q) => `${quote(q)}に合うネコが見つかりません。別の言葉で探すか、下のカードを見てください。`,
  count: (n) => n ? `${n}匹のネコが見つかりました` : "合うネコがいません",
});
