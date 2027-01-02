// 움직이는 사무실과 찾기가 쓰는 스페인어. 냥이 이름과 일의 내용은 tools/build.py가 content/에서 가져와 이 뒤에 붙인다.
import { TALK, WORDS } from "../words.js";
const quote = (s) => `«${s.replace(/«/g, "“").replace(/»/g, "”")}»`;  // 따옴표 안의 따옴표는 모양이 다르다
// 원어민이 확인하지 않은 번역이다.

Object.assign(WORDS, {
  small: "a al como con cual de del donde el ella en es esta este la las le lo los me mi mis necesito no o para por puedo que quiero se si sin su sus un una uno unos unas y yo",  // 찾을 때 건너뛰는 낱말
  pause: "Pausar", play: "Seguir",
  bell: "¡Nueva tarea!", again: "¿Lo miras otra vez?", retry: "Lo reviso otra vez", pass: "¡Aprobado!",
  fresh: "Nueva", given: "Asignada", reading: "Consulta a Neo", showing: "Se lo muestra a Archon", fixing: "Lo corrige", passed: "Aprobada", done: "Terminada",
  came: (ask) => `Tarea: ${quote(ask)}`,
  order: (name) => `Archon le da la tarea a ${name}`,
  read: (name) => `${name} recibe conocimiento de Neo`,
  show: (name) => `${name} le muestra el resultado a Archon`,
  back: (name) => `No pasa. ${name} lo revisa otra vez`,
  reshow: (name) => `${name} muestra el resultado corregido`,
  learn: "Aprobado. La lección va a la wiki de Neo",
  wrote: (title) => `Nuevo en la wiki: ${quote(title)}`,
  rewrote: (title) => `Wiki al día: ${quote(title)}`,
  knock: "Toc, toc", who: "¡Ya voy!", welcome: "¡Adelante!", snap: "¡Clic!", bye: "¡Hasta pronto!",
  coming: "Una visita viene por el camino",
  meet: "Prism sale a recibirla a la puerta",
  knocks: "Toc, toc. La visita llama a la puerta",
  scan: "Prism la examina con luz de arcoíris",
  open: "Todo en orden. Prism abre la puerta",
  brings: "La visita le deja una tarea a Atlas",
  yawn: "Uaaah", yikes: "¡Ay!", huh: "¿Eh?", koi: "¡Una carpa!",
  whistle: "¡Piii!", half: "¡Descanso!",
  patrol: "Arena toca el silbato y sale a dar una vuelta por la oficina",
  sofa: "Arena se toma un respiro en el sofá",
  wakes: "El gato dormilón se despierta y se estira",
  strolls: "Pasa tan tranquilo delante de Archon",
  leaps: "Salta el muro y se va de paseo",
  naps: "Vuelve del paseo y se echa otra siesta",
  none: (q) => `Ningún gato coincide con ${quote(q)}. Prueba otra palabra o mira las tarjetas de abajo.`,
  count: (n) => n ? `${n} ${n === 1 ? "gato encontrado" : "gatos encontrados"}` : "Ningún gato encontrado",
});
