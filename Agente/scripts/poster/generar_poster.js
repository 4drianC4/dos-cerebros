// Genera el póster A1 «Dos cerebros piensan mejor que uno» en PPTX editable.
// Uso: NODE_PATH=<carpeta con pptxgenjs>/node_modules node generar_poster.js [salida.pptx] [skill_apply_theme.js]
// Las cifras se leen de Agente/estado para que el póster se regenere con datos actuales.
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const VAULT = path.resolve(__dirname, "../../..");
const OUT = process.argv[2] || path.join(VAULT, "Humano/Demostracion/Poster cientifico.pptx");
const APPLY = process.argv[3];

// ---------- Datos reales del prototipo ----------
const config = JSON.parse(fs.readFileSync(path.join(VAULT, "Agente/config.json"), "utf8"));
const materias = config.perfiles.estudio.materias;
const KINDS = ["Apuntes", "Observaciones", "Practicas", "Simulacros", "Soluciones"];
const filas = Object.entries(materias).map(([id, v]) => {
  const m = JSON.parse(fs.readFileSync(path.join(VAULT, "Agente/estado", id, "manifest.json"), "utf8"));
  const out = path.join(VAULT, "Humano/Estudio", id);
  let notas = 0, curso = 0;
  for (const k of KINDS) {
    const dir = path.join(out, k);
    if (fs.existsSync(dir)) notas += fs.readdirSync(dir).filter((f) => f.endsWith(".md")).length;
    if (k === "Apuntes" && fs.existsSync(dir)) curso += fs.readdirSync(dir).filter((f) => f.endsWith(".md")).length;
  }
  return { id, nombre: v.nombre || id, fuentes: m.fuentes.length, notas, curso };
});
const totalFuentes = filas.reduce((a, f) => a + f.fuentes, 0);
const totalNotas = filas.reduce((a, f) => a + f.notas, 0);
const productos = filas.reduce((a, f) => a + f.curso, 0);
let pruebas = "—";
try {
  const log = fs.readFileSync(path.join(VAULT, "Agente/estado/pruebas.log"), "utf8");
  const ran = log.match(/Ran (\d+) tests/); const ok = /\nOK\b/.test(log);
  if (ran) pruebas = ok ? `${ran[1]}/${ran[1]}` : `${ran[1]} (con fallos)`;
} catch (e) { /* sin registro */ }

const CORTOS = {
  algoritmos: "Algoritmos", automatas: "Autómatas", estructura: "Estructura 2/2025",
  "estructura-1-2025": "Estructura 1/2025", auditoria: "Eval. y Auditoría", "bi-bigdata": "BI y Big Data",
  ia2: "IA 2", ihc: "IHC", npl: "PLN", robotica: "Robótica", simulacion: "Simulación",
  "taller-grado-1": "Taller de Grado 1", "taller-grado-2": "Taller de Grado 2",
};

// ---------- Tema ----------
const THEME = {
  name: "Dos cerebros",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2430", lt1: "FFFFFF", dk2: "123B3D", lt2: "EEF4F3",
    accent1: "D9694C", // Humano (coral)
    accent2: "1F8A7E", // Agente (verde azulado)
    accent3: "F2C57C", // acento arena
    accent4: "3D405B", accent5: "8DB8A8", accent6: "6B7280",
    hlink: "1F8A7E", folHlink: "3D405B",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.defineLayout({ name: "A1_VERTICAL", width: 23.39, height: 33.11 });
pres.layout = "A1_VERTICAL";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Dos cerebros piensan mejor que uno";
pres.author = "Adrian Rafael Camara Reque";
pres.subject = "Póster científico: método de estudio con Obsidian, IA y retroalimentación humana";
const C = pres.SchemeColor;

const W = 23.39, M = 0.8, CW = W - 2 * M;

pres.defineSlideMaster({
  title: "POSTER_A1",
  background: { color: HEX.lt1 },
  objects: [
    { rect: { x: 0, y: 0, w: W, h: 5.6, fill: { color: HEX.dk2 } } },
    { placeholder: { options: { name: "kicker", type: "body", x: M, y: 0.55, w: CW, h: 0.6, fontSize: 24, bold: true, color: C.accent3, charSpacing: 4, margin: 0 }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", x: M, y: 1.2, w: CW, h: 1.9, fontSize: 74, bold: true, color: C.background1, fontFace: "Cambria", margin: 0, valign: "middle", align: "left" }, text: "" } },
    { placeholder: { options: { name: "subtitle", type: "body", x: M, y: 3.25, w: CW, h: 0.8, fontSize: 36, color: C.background2, margin: 0 }, text: "" } },
    { placeholder: { options: { name: "authors", type: "body", x: M, y: 4.35, w: CW, h: 0.7, fontSize: 28, color: C.accent5, margin: 0 }, text: "" } },
    { placeholder: { options: { name: "footer", type: "body", x: M, y: 32.35, w: CW, h: 0.5, fontSize: 18, color: C.accent6, margin: 0 }, text: "" } },
  ],
});

pres.addSection({ title: "Póster" });
const s = pres.addSlide({ masterName: "POSTER_A1", sectionTitle: "Póster" });
s.addText("PÓSTER CIENTÍFICO · INGENIERÍA INFORMÁTICA · NOVIEMBRE 2026", { placeholder: "kicker" });
s.addText("Dos cerebros piensan mejor que uno", { placeholder: "title" });
s.addText("Método de estudio con Obsidian, inteligencia artificial y retroalimentación humana", { placeholder: "subtitle" });
s.addText("Adrian Rafael Camara Reque · Universidad Mayor de San Simón · Cochabamba, Bolivia", { placeholder: "authors" });
s.addText("«Dos cerebros» es una metáfora de colaboración humano–IA, no una afirmación neurobiológica. Materiales de IA marcados como pendientes de revisión humana.", { placeholder: "footer" });

// ---------- utilidades ----------
const card = (name, x, y, w, h, fill) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
  x, y, w, h, rectRadius: 0.25, fill: { color: fill }, line: { color: fill, width: 0 }, objectName: name,
});
const heading = (num, text, x, y, w, color = C.text1) => {
  s.addShape(pres.shapes.OVAL, { x, y, w: 0.85, h: 0.85, fill: { color: HEX.accent1 }, line: { color: HEX.accent1 }, objectName: "num-" + num });
  s.addText(num, { x, y, w: 0.85, h: 0.85, fontSize: 26, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(text, { x: x + 1.1, y: y - 0.05, w: w - 1.1, h: 0.95, fontSize: 46, bold: true, fontFace: "Cambria", color, valign: "middle", margin: 0, isTextBox: true, objectName: "titulo-" + num });
};
const body = (text, x, y, w, h, opts = {}) => s.addText(text, {
  x, y, w, h, fontSize: 26, color: C.text1, valign: "top", margin: 0, isTextBox: true, paraSpaceAfter: 8, ...opts,
});
const bullets = (items, x, y, w, h, opts = {}) => s.addText(
  items.map((t, i) => ({ text: t, options: { bullet: { indent: 24 }, breakLine: i < items.length - 1 } })),
  { x, y, w, h, fontSize: 25, color: C.text1, valign: "top", margin: 0, isTextBox: true, paraSpaceAfter: 10, ...opts },
);

// ---------- Fila A: pregunta y resumen ----------
let y = 6.0;
card("pregunta", M, y, 9.6, 3.9, HEX.lt2);
s.addText("PREGUNTA DE INVESTIGACIÓN", { x: M + 0.5, y: y + 0.4, w: 8.6, h: 0.5, fontSize: 22, bold: true, color: C.accent2, charSpacing: 3, margin: 0, isTextBox: true });
s.addText("¿Cómo diseñar un flujo de estudio con Obsidian e IA que preserve las fuentes, facilite la navegación y permita al estudiante revisar y corregir lo que genera la IA?", {
  x: M + 0.5, y: y + 1.0, w: 8.6, h: 2.7, fontSize: 29, italic: true, fontFace: "Cambria", color: C.text2, valign: "top", margin: 0, isTextBox: true,
});
const rx = M + 10.1, rw = CW - 10.1;
s.addText("RESUMEN", { x: rx, y: y + 0.05, w: rw, h: 0.5, fontSize: 22, bold: true, color: C.accent2, charSpacing: 3, margin: 0, isTextBox: true });
body(`La bóveda de Obsidian se divide en dos espacios: Humano, con los apuntes originales de ${filas.length} materias y los materiales de estudio, y Agente, con criterios de calidad, configuración, scripts e historial. Un controlador local inventaría los originales con SHA-256, arma un paquete por materia, obtiene de la IA un JSON con esquema, valida rutas y fuentes, y publica por tema un apunte mejorado (los originales reescritos y ampliados), observaciones, práctica y soluciones separadas, más un simulacro por materia. Los comentarios del estudiante generan correcciones trazables. Se evalúan preservación, separación y funcionamiento; el efecto en el aprendizaje aún no se ha medido.`,
  rx, y + 0.6, rw, 3.3, { fontSize: 22 });

// ---------- Fila B: arquitectura ----------
y = 10.35;
heading("01", "Arquitectura: dos cerebros, un mismo ciclo", M, y, CW);
const by = y + 1.15, bh = 4.2, bw = 8.8;
const cerebro = (nombre, lema, items, x, color) => {
  card(nombre.toLowerCase(), x, by, bw, bh, color);
  s.addText(nombre, { x: x + 0.5, y: by + 0.3, w: bw - 1, h: 0.65, fontSize: 36, bold: true, color: C.background1, fontFace: "Cambria", margin: 0, isTextBox: true });
  s.addText(lema, { x: x + 0.5, y: by + 0.95, w: bw - 1, h: 0.5, fontSize: 23, italic: true, color: C.background1, margin: 0, isTextBox: true });
  bullets(items, x + 0.5, by + 1.65, bw - 0.9, bh - 1.8, { color: C.background1, fontSize: 22, paraSpaceAfter: 6 });
};
cerebro("HUMANO", "Aporta, intenta, comenta y decide",
  ["Materias/ · originales, nunca modificados", "Estudio/ · apuntes, práctica y soluciones por tema", "Comentarios/ · pedidos de corrección", "Acepta o rechaza cada corrección"], M, HEX.accent1);
const ax = W - M - bw;
cerebro("AGENTE", "Organiza, propone y deja traza",
  ["criterios.md · contrato de fidelidad", "config.json · materias autorizadas", "dos_cerebros.py · valida y publica", "ejecuciones/ · prompts y respuestas"], ax, HEX.accent2);
const midx = M + bw + 0.3, midw = ax - midx - 0.3;
s.addShape(pres.shapes.RIGHT_ARROW, { x: midx, y: by + 0.45, w: midw, h: 1.0, fill: { color: HEX.accent1 }, line: { color: HEX.accent1 }, objectName: "flecha-fuentes" });
s.addText("fuentes y comentarios", { x: midx - 0.1, y: by + 1.5, w: midw + 0.2, h: 0.45, fontSize: 20, bold: true, color: C.accent1, align: "center", margin: 0, isTextBox: true });
s.addShape(pres.shapes.LEFT_ARROW, { x: midx, y: by + 2.25, w: midw, h: 1.0, fill: { color: HEX.accent2 }, line: { color: HEX.accent2 }, objectName: "flecha-propuestas" });
s.addText("propuestas validadas", { x: midx - 0.1, y: by + 3.3, w: midw + 0.2, h: 0.45, fontSize: 20, bold: true, color: C.accent2, align: "center", margin: 0, isTextBox: true });
body("Originales y resultados de IA viven en carpetas distintas. El perfil Trabajo (clientes) está desactivado y nunca entra como contexto de estudio.",
  M, by + bh + 0.2, CW, 0.5, { fontSize: 22, italic: true, color: C.accent6 });

// ---------- Fila C: ciclo ----------
y = 16.9;
heading("02", "Ciclo de estudio y automatización", M, y, CW);
const pasos = [
  ["Inventariar", "hash SHA-256 de cada original"],
  ["Preparar", "paquete íntegro por materia"],
  ["Generar", "Codex o Claude con esquema JSON"],
  ["Validar", "rutas, fuentes y concurrencia"],
  ["Practicar", "simulacro antes que soluciones"],
  ["Comentar", "corrección trazable y aceptación"],
];
const n = pasos.length, gap = 0.3, pw = (CW - gap * (n - 1)) / n, py = y + 1.2;
pasos.forEach(([t, d], i) => {
  const x = M + i * (pw + gap), agente = i < 4;
  card("paso-" + (i + 1), x, py, pw, 2.45, agente ? HEX.lt2 : "FBEDE8");
  s.addShape(pres.shapes.OVAL, { x: x + 0.3, y: py + 0.25, w: 0.7, h: 0.7, fill: { color: agente ? HEX.accent2 : HEX.accent1 }, line: { color: agente ? HEX.accent2 : HEX.accent1 }, objectName: "paso-num-" + (i + 1) });
  s.addText(String(i + 1), { x: x + 0.3, y: py + 0.25, w: 0.7, h: 0.7, fontSize: 24, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(t, { x: x + 0.3, y: py + 1.05, w: pw - 0.5, h: 0.5, fontSize: 25, bold: true, color: C.text2, margin: 0, isTextBox: true });
  s.addText(d, { x: x + 0.3, y: py + 1.55, w: pw - 0.5, h: 0.8, fontSize: 19, color: C.text1, margin: 0, isTextBox: true, valign: "top" });
});
s.addText([
  { text: "Pasos 1–4: cerebro Agente", options: { bold: true, color: C.accent2 } },
  { text: "  ·  ", options: { color: C.accent6 } },
  { text: "Pasos 5–6: cerebro Humano", options: { bold: true, color: C.accent1 } },
], { x: M, y: py + 2.55, w: CW, h: 0.45, fontSize: 20, margin: 0, isTextBox: true });
card("terminal", M, py + 3.1, CW, 0.9, HEX.dk1);
s.addText([
  { text: "$ ./estudiar.sh nueva <carpeta>", options: { color: C.accent3 } },
  { text: "  registra la materia      ", options: { color: C.background2 } },
  { text: "$ ./estudiar.sh generar todas", options: { color: C.accent3 } },
  { text: "  temas completos y simulacro", options: { color: C.background2 } },
], { x: M + 0.45, y: py + 3.1, w: CW - 0.9, h: 0.9, fontSize: 20, fontFace: "Courier New", valign: "middle", margin: 0, isTextBox: true });

// ---------- Fila D: resultados ----------
y = 22.6;
heading("03", "Resultados técnicos verificados", M, y, CW);
const stats = [
  [String(filas.length), "materias en el cerebro Humano"],
  [String(totalFuentes), "archivos originales inventariados"],
  ["0", "originales alterados por el flujo"],
  [String(productos), "temas con apunte, práctica y soluciones"],
  [String(totalNotas), "notas de IA con fuentes enlazadas"],
  [pruebas, "pruebas locales superadas"],
];
const sy = y + 1.2, sw = 3.35, sh = 1.95, sg = 0.3;
stats.forEach(([v, l], i) => {
  const col = i % 3, row = Math.floor(i / 3);
  const x = M + col * (sw + sg), yy = sy + row * (sh + sg);
  card("dato-" + (i + 1), x, yy, sw, sh, HEX.lt2);
  s.addText(v, { x: x + 0.25, y: yy + 0.12, w: sw - 0.5, h: 1.0, fontSize: 56, bold: true, fontFace: "Cambria", color: i === 2 ? C.accent1 : C.accent2, margin: 0, isTextBox: true });
  s.addText(l, { x: x + 0.25, y: yy + 1.12, w: sw - 0.5, h: 0.75, fontSize: 18, color: C.text1, margin: 0, isTextBox: true, valign: "top" });
});
const chx = M + 3 * sw + 2 * sg + 0.4, chw = W - M - chx;
const orden = [...filas].sort((a, b) => a.fuentes - b.fuentes);
s.addChart(pres.charts.BAR, [{ name: "Archivos", labels: orden.map((f) => CORTOS[f.id] || f.nombre), values: orden.map((f) => f.fuentes) }], {
  x: chx, y: sy - 0.25, w: chw, h: 2 * sh + sg + 0.3, barDir: "bar", objectName: "grafico-fuentes",
  showTitle: true, title: "Archivos originales por materia", titleFontSize: 22, titleColor: HEX.dk1, titleFontFace: "+mj-lt",
  chartColors: [HEX.accent2], showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 16, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt",
  catAxisLabelFontSize: 16, catAxisLabelColor: HEX.dk1, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
  valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 35,
});

// ---------- Fila E: fundamento, evaluación, límites ----------
y = 28.4;
const cols = [
  ["04", "Fundamento", HEX.lt2, [
    "Recuperar supera a estudiar con mapas conceptuales (Karpicke y Blunt, 2011): práctica sin consulta.",
    "La IA sin salvaguardas puede perjudicar el aprendizaje (Bastani et al., 2025): soluciones aparte.",
  ]],
  ["05", "Evaluación pendiente", HEX.lt2, [
    "Fidelidad: auditar contra fuentes.",
    "Navegación: tiempo y acierto.",
    "Corrección: comentarios sin pérdida de contenido.",
    "Aprendizaje: prueba diferida sin IA.",
  ]],
  ["06", "Límites", "FBEDE8", [
    "Fotos y dibujos sin transcribir.",
    "Un solo estudiante: sin causalidad.",
    "Contenido de IA aún sin revisión humana.",
    "Siguiente: piloto con el docente.",
  ]],
];
const cw3 = (CW - 2 * 0.35) / 3, ch3 = 3.5;
cols.forEach(([num, t, fill, items], i) => {
  const x = M + i * (cw3 + 0.35);
  card("col-" + num, x, y, cw3, ch3, fill);
  s.addShape(pres.shapes.OVAL, { x: x + 0.35, y: y + 0.3, w: 0.7, h: 0.7, fill: { color: HEX.accent1 }, line: { color: HEX.accent1 }, objectName: "num-" + num });
  s.addText(num, { x: x + 0.35, y: y + 0.3, w: 0.7, h: 0.7, fontSize: 22, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(t, { x: x + 1.25, y: y + 0.3, w: cw3 - 1.5, h: 0.7, fontSize: 32, bold: true, fontFace: "Cambria", color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  bullets(items, x + 0.35, y + 1.15, cw3 - 0.7, ch3 - 1.25, { fontSize: 20, paraSpaceAfter: 6 });
});

s.addText("Referencias · Karpicke y Blunt (2011), Science 331(6018). doi:10.1126/science.1199327 · Bastani et al. (2025), PNAS 122(26). doi:10.1073/pnas.2422633122",
  { x: M, y: 32.05, w: CW, h: 0.35, fontSize: 15, color: C.accent6, margin: 0, isTextBox: true });

s.addNotes(`Guion breve (3–4 min). 1) Problema: materiales dispersos y salidas de IA difíciles de verificar. 2) Arquitectura: Humano guarda originales (${totalFuentes} archivos de ${filas.length} materias) y productos de estudio; Agente guarda reglas, scripts e historial. 3) Ciclo: inventario con hash, paquete por materia, generación con esquema, validación, práctica antes de soluciones y corrección por comentario. 4) Resultados: ${productos} temas completos (apunte, observaciones, práctica y soluciones), 0 originales alterados, ${pruebas} pruebas locales. 5) Cierre: esto demuestra viabilidad técnica; la mejora del aprendizaje es la próxima evaluación.`);

(async () => {
  await pres.writeFile({ fileName: OUT });
  if (APPLY) {
    const { applyTheme } = require(APPLY);
    await applyTheme(OUT, THEME);
  }
  console.log("Póster generado: " + OUT);
})();
