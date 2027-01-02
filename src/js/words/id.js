// 움직이는 사무실과 찾기가 쓰는 인도네시아어. 냥이 이름과 일의 내용은 tools/build.py가 content/에서 가져와 이 뒤에 붙인다.
import { TALK, WORDS } from "../words.js";
const quote = (s) => `“${s.replace(/“/g, "‘").replace(/”/g, "’")}”`;  // 따옴표 안의 따옴표는 모양이 다르다
// 원어민이 확인하지 않은 번역이다.

Object.assign(WORDS, {
  small: "ada agar aku atau bagaimana bisa cara dan dari dengan di gimana ini ingin itu jadi ke kepada mau oleh pada saya supaya untuk yang",  // 찾을 때 건너뛰는 낱말
  pause: "Jeda", play: "Lanjut",
  bell: "Ada tugas baru!", again: "Coba cek lagi?", retry: "Saya cek lagi", pass: "Lolos!",
  fresh: "Baru", given: "Ditugaskan", reading: "Bertanya ke Neo", showing: "Menunjukkan ke Archon", fixing: "Memperbaiki", passed: "Lolos", done: "Selesai",
  came: (ask) => `Tugas: ${quote(ask)}`,
  order: (name) => `Archon memberi tugas kepada ${name}`,
  read: (name) => `${name} mendapat pengetahuan dari Neo`,
  show: (name) => `${name} menunjukkan hasil kepada Archon`,
  back: (name) => `Perlu diperbaiki. ${name} memeriksanya lagi`,
  reshow: (name) => `${name} menunjukkan hasil perbaikan`,
  learn: "Lolos. Pelajarannya dicatat di wiki Neo",
  wrote: (title) => `Baru di wiki: ${quote(title)}`,
  rewrote: (title) => `Wiki diperbarui: ${quote(title)}`,
  knock: "Tok tok", who: "Sebentar!", welcome: "Silakan masuk!", snap: "Cekrek!", bye: "Sampai jumpa!",
  coming: "Ada tamu datang dari ujung jalan",
  meet: "Prism pergi ke pintu untuk menyambut",
  knocks: "Tok tok, tamu mengetuk pintu",
  scan: "Prism memeriksa tamu dengan cahaya pelangi",
  open: "Aman. Prism membukakan pintu",
  brings: "Tamu memberi tugas kepada Atlas",
  yawn: "Hoaam", yikes: "Kaget!", huh: "Hah?", koi: "Ada koi!",
  whistle: "Priiit!", half: "Turun minum!",
  patrol: "Arena meniup peluit lalu berkeliling kantor",
  sofa: "Arena beristirahat di sofa",
  wakes: "Kucing yang tidur siang bangun dan menggeliat",
  strolls: "Ia lewat santai di depan Archon",
  leaps: "Ia melompati tembok untuk jalan-jalan",
  naps: "Selesai jalan-jalan, waktunya tidur lagi",
  none: (q) => `Tidak ada kucing yang cocok dengan ${quote(q)}. Coba kata lain atau lihat kartu di bawah.`,
  count: (n) => n ? `${n} kucing ditemukan` : "Tidak ada kucing yang cocok",
});
