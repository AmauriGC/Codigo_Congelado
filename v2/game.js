"use strict";

/* ============================================================
   Código Congelado v2 — lógica del juego (navegador)

   El juego ocupa toda la pantalla. Se dibuja en <canvas>:
   - Fondo: la imagen img/fondo_juego.png (paisaje nevado).
   - El personaje (sprites de /img, con el fondo recortado) camina
     libremente con A S D W; alterna parado -> paso1 -> parado -> paso2 -> ...
   - Arriba a la derecha aparece el cuadro con la pregunta.
   - Abajo hay 3 plataformas: cada una es una opción de respuesta.
   - Si te paras 3 segundos seguidos sobre una plataforma, se envía
     esa respuesta y el servidor (Python) dice si es correcta.
   - Aciertas: +10 pts. Fallas: -1 vida (las trampas quitan 2).
   - Preguntas premio: si las aciertas ganas x2, +1 vida o +1 ficha
     para revivir. Sin vidas y con ficha -> revives con 1 vida.
   - Se acaban las preguntas -> victoria. Sin vidas ni fichas -> derrota.
   ============================================================ */

/* ---------------- Constantes de juego ---------------- */
const VEL_REL = 0.36;            // velocidad del personaje (fracción del alto por segundo)
const PASO_MS = 120;             // cada cuánto cambia el frame al caminar
// Ciclo de caminata: intercala el frame "parado" entre cada paso para que se
// note el movimiento de los pies -> parado, paso1, parado, paso2, parado, paso3, ...
const CICLO_PASOS = ["parado", "paso1", "parado", "paso2", "parado", "paso3"];
const SEG_PARA_RESPONDER = 3;    // segundos parado sobre una plataforma
const LETRAS = ["A", "B", "C"];
const VIDAS_INICIALES = 3;
const PUNTOS_ACIERTO = 10;

/* ---------------- Imágenes ---------------- */
const ARCHIVOS_IMG = {
  fondo: "fondo_juego.png",
  parado_der: "nez_parado_derecha.png",
  parado_izq: "nez_parado_izquierda.png",
  paso1_der: "nez_paso_1_derecha.png",
  paso2_der: "nez_paso_2_derecha.png",
  paso3_der: "nez_paso_3_derecha.png",
  paso1_izq: "nez_paso_1_izquierda.png",
  paso2_izq: "nez_paso_2_izquierda.png",
  paso3_izq: "nez_paso_3_izquierda.png",
};
const IMG = {};

/* ---------------- Medidas que dependen del tamaño de pantalla ---------------- */
let ANCHO = 960, ALTO = 600;     // tamaño lógico del canvas (= tamaño en pantalla)
let PLAT_Y = 0;                  // y donde empiezan las plataformas
let Y_TOP_JUEGO = 0;             // límite superior por el que puede andar el personaje
let LANE_TOP = 0;                // y donde empiezan los carriles
let X_INICIO = 0, Y_INICIO = 0;  // dónde aparece el personaje
const PLATAFORMAS = [{}, {}, {}]; // las 3 opciones (rectángulos)

/* ---------------- Estado del juego ---------------- */
const estado = {
  fase: "inicio",        // "inicio" | "jugando" | "feedback" | "fin"
  preguntas: [],
  indice: 0,
  vidas: VIDAS_INICIALES,
  puntos: 0,
  aciertos: 0,
  fichasRevivir: 0,
  bonusX2: false,
  gameOver: false,
  platStanding: -1,
  platTimer: 0,
  esperandoContinuar: false,
};

const jugador = {
  x: 0, y: 0,            // (x, y) = punto donde se apoyan los pies
  w: 80, h: 130,
  facing: "der",
  moviendo: false,
  pasoIdx: 0, pasoT: 0,
};

/* ---------------- Atajos al DOM ---------------- */
const $ = (sel) => document.querySelector(sel);
const pantallas = {
  inicio: $("#pantalla-inicio"),
  juego: $("#pantalla-juego"),
  resultado: $("#pantalla-resultado"),
};
const lienzo = $("#lienzo");
const ctx = lienzo.getContext("2d");

function mostrarPantalla(nombre) {
  Object.values(pantallas).forEach((p) => p.classList.remove("activa"));
  pantallas[nombre].classList.add("activa");
}

/* ============================================================
   TAMAÑO DEL CANVAS Y CÁLCULO DE LAS POSICIONES
   ============================================================ */
function ajustarLienzo() {
  const rect = lienzo.getBoundingClientRect();
  const w = Math.max(320, Math.round(rect.width) || window.innerWidth);
  const h = Math.max(320, Math.round(rect.height) || window.innerHeight);
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  lienzo.width = Math.round(w * dpr);
  lienzo.height = Math.round(h * dpr);
  ANCHO = w;
  ALTO = h;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);   // dibujamos en unidades lógicas
  recalcularLayout();
}

function recalcularLayout() {
  // --- plataformas en la franja de abajo (bajas, para no comerse la vista) ---
  const margen = Math.max(16, ANCHO * 0.022);
  const hueco = Math.max(14, ANCHO * 0.026);
  const platW = (ANCHO - margen * 2 - hueco * 2) / 3;
  const platH = Math.max(78, Math.min(ALTO * 0.135, 118));
  PLAT_Y = ALTO - platH - Math.max(34, ALTO * 0.05);   // hueco abajo para la pastilla de ayuda
  for (let i = 0; i < 3; i++) {
    PLATAFORMAS[i].x = margen + i * (platW + hueco);
    PLATAFORMAS[i].y = PLAT_Y;
    PLATAFORMAS[i].w = platW;
    PLATAFORMAS[i].h = platH;
  }

  // --- zonas de juego ---
  Y_TOP_JUEGO = Math.min(ALTO * 0.30, PLAT_Y - 90);
  LANE_TOP = Math.min(ALTO * 0.32, PLAT_Y - 70);
  X_INICIO = ANCHO / 2;                                  // el personaje aparece centrado
  Y_INICIO = Y_TOP_JUEGO + (PLAT_Y - Y_TOP_JUEGO) * 0.45;

  // --- tamaño del personaje, proporcional al alto de la pantalla ---
  jugador.h = Math.max(110, Math.min(ALTO * 0.24, 215));
  const ref = IMG.parado_der;
  const aspecto = (ref && ref.naturalWidth > 0) ? (ref.naturalWidth / ref.naturalHeight) : 0.4;
  jugador.w = jugador.h * aspecto;

  // si el personaje quedó fuera de los límites tras un resize, lo recolocamos
  jugador.x = clamp(jugador.x || X_INICIO, jugador.w / 2 + 6, ANCHO - jugador.w / 2 - 6);
  jugador.y = clamp(jugador.y || Y_INICIO, Y_TOP_JUEGO, ALTO - 4);
}

window.addEventListener("resize", () => { if (bucleIniciado) ajustarLienzo(); });

/* ============================================================
   CARGA DE IMÁGENES
   ============================================================ */
function cargarImagenes() {
  const claves = Object.keys(ARCHIVOS_IMG);
  return new Promise((resolve) => {
    let listas = 0;
    claves.forEach((clave) => {
      const img = new Image();
      img.onload = img.onerror = () => {
        listas += 1;
        if (listas === claves.length) resolve();
      };
      img.src = "/img/" + ARCHIVOS_IMG[clave];
      IMG[clave] = img;
    });
  });
}

/* ============================================================
   INICIAR / REINICIAR PARTIDA
   ============================================================ */
let bucleIniciado = false;

async function iniciarJuego() {
  let datos;
  try {
    const resp = await fetch("/api/ronda");
    datos = await resp.json();
  } catch (e) {
    alert(
      "No se pudo cargar la ronda de preguntas.\n\n" +
      "Inicia el juego con 'python3 app.py' y ábrelo desde http://localhost:8000 " +
      "(no abriendo index.html directamente)."
    );
    return;
  }
  estado.preguntas = datos.preguntas || [];
  if (estado.preguntas.length === 0) {
    alert("No hay preguntas disponibles. Revisa preguntas_v2.py.");
    return;
  }

  estado.indice = 0;
  estado.vidas = VIDAS_INICIALES;
  estado.puntos = 0;
  estado.aciertos = 0;
  estado.fichasRevivir = 0;
  estado.bonusX2 = false;
  estado.gameOver = false;
  estado.esperandoContinuar = false;

  mostrarPantalla("juego");
  ajustarLienzo();        // ahora la pantalla del juego ya tiene tamaño real
  resetJugador();
  cargarPregunta(0);
  ocultarFeedback();
  estado.fase = "jugando";

  if (!bucleIniciado) {
    bucleIniciado = true;
    requestAnimationFrame(bucle);
  }
}

function resetJugador() {
  jugador.x = X_INICIO;
  jugador.y = Y_INICIO;
  jugador.facing = "der";
  jugador.moviendo = false;
  jugador.pasoIdx = 0;
  jugador.pasoT = 0;
  estado.platStanding = -1;
  estado.platTimer = 0;
}

/* ============================================================
   CARGAR UNA PREGUNTA EN EL CUADRO
   ============================================================ */
function estrellas(dif) { return "★".repeat(dif) + "☆".repeat(5 - dif); }
function textoPremio(premio) {
  if (premio === "x2") return "×2 puntos";
  if (premio === "vida") return "+1 vida";
  if (premio === "revivir") return "revivir gratis";
  return "sorpresa";
}

function cargarPregunta(i) {
  const p = estado.preguntas[i];
  const cuadro = $("#cuadro");
  cuadro.classList.remove("cuadro-normal", "cuadro-premio", "cuadro-trampa");

  let banner;
  if (p.tipo === "premio") {
    cuadro.classList.add("cuadro-premio");
    banner = "★ PREGUNTA PREMIO — " + textoPremio(p.premio);
  } else if (p.tipo === "trampa") {
    cuadro.classList.add("cuadro-trampa");
    banner = "⚠️ PREGUNTA TRAMPA — fallar cuesta 2 vidas";
  } else {
    cuadro.classList.add("cuadro-normal");
    banner = "PREGUNTA " + (i + 1);
  }
  $("#cuadro-banner").textContent = banner;
  $("#cuadro-meta").textContent = `${p.tema} · ${estrellas(p.dificultad)}`;
  $("#cuadro-pregunta").textContent = p.pregunta;
  $("#cuadro-codigo").querySelector("code").textContent = p.codigo || "";

  actualizarHUD();
}

/* ============================================================
   HUD
   ============================================================ */
function actualizarHUD() {
  const v = estado.vidas;
  $("#hud-vidas").textContent = v > 0 ? "❤️".repeat(v) : "💔";
  $("#hud-puntos").textContent = `${estado.puntos} pts`;
  $("#hud-revivir").textContent = `⭐ ${estado.fichasRevivir}`;
  $("#hud-x2").classList.toggle("oculto", !estado.bonusX2);
  $("#hud-progreso").textContent = `${estado.indice + 1} / ${estado.preguntas.length}`;
}

/* ============================================================
   ENVIAR UNA RESPUESTA (tras 3 s sobre una plataforma)
   ============================================================ */
async function enviarRespuesta(idx) {
  estado.fase = "feedback";
  estado.platStanding = -1;
  estado.platTimer = 0;
  jugador.moviendo = false;

  const p = estado.preguntas[estado.indice];
  let r;
  try {
    const resp = await fetch("/api/responder", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ id: p.id, opcion: idx }),
    });
    r = await resp.json();
  } catch (e) {
    estado.fase = "jugando";
    alert("Problema de conexión con el servidor. Inténtalo otra vez.");
    return;
  }

  let titulo, detalle, clase;

  if (r.correcto) {
    clase = "exito";
    let ganados = PUNTOS_ACIERTO;
    let nota = "";
    if (estado.bonusX2) { ganados = PUNTOS_ACIERTO * 2; estado.bonusX2 = false; nota = "  (¡bonus ×2!)"; }
    estado.puntos += ganados;
    estado.aciertos += 1;
    titulo = `¡Correcto!  +${ganados} pts${nota}`;
    detalle = `Elegiste ${LETRAS[idx]}) ${p.opciones[idx]}`;

    if (p.tipo === "premio") {
      if (p.premio === "x2") { estado.bonusX2 = true; detalle += "  ·  PREMIO: tu próximo acierto vale ×2"; }
      else if (p.premio === "vida") { estado.vidas += 1; detalle += "  ·  PREMIO: +1 vida ❤️"; }
      else if (p.premio === "revivir") { estado.fichasRevivir += 1; detalle += "  ·  PREMIO: +1 ficha para revivir ⭐"; }
    }
  } else {
    clase = "fallo";
    const penal = (p.tipo === "trampa") ? 2 : 1;
    estado.vidas -= penal;
    titulo = (p.tipo === "trampa") ? `¡Caíste en la trampa!  −${penal} vidas` : "Incorrecto.  −1 vida";
    detalle = `La respuesta correcta era ${LETRAS[r.indice_correcto]}) ${r.texto_correcto}`;

    if (estado.vidas <= 0) {
      if (estado.fichasRevivir > 0) {
        estado.fichasRevivir -= 1;
        estado.vidas = 1;
        detalle += "  ·  Usaste una ficha ⭐: ¡revives con 1 vida!";
      } else {
        estado.gameOver = true;
        detalle += "  ·  Te quedaste sin vidas…";
      }
    }
  }

  mostrarFeedback(clase, titulo, detalle, r.explicacion || "");
  actualizarHUD();
  estado.esperandoContinuar = true;
}

function mostrarFeedback(clase, titulo, detalle, explica) {
  const fb = $("#feedback");
  fb.classList.remove("oculto", "exito", "fallo");
  fb.classList.add(clase);
  $("#feedback-titulo").textContent = titulo;
  $("#feedback-detalle").textContent = detalle;
  $("#feedback-explica").textContent = explica;
}
function ocultarFeedback() { $("#feedback").classList.add("oculto"); }

/* ============================================================
   AVANZAR / TERMINAR
   ============================================================ */
function avanzar() {
  ocultarFeedback();
  if (estado.gameOver) { terminar(false); return; }
  estado.indice += 1;
  if (estado.indice >= estado.preguntas.length) { terminar(true); return; }
  resetJugador();
  cargarPregunta(estado.indice);
  estado.fase = "jugando";
}

function terminar(gano) {
  estado.fase = "fin";
  const titulo = $("#titulo-resultado");
  titulo.classList.remove("victoria", "derrota");
  if (gano) {
    titulo.textContent = "¡Victoria!";
    titulo.classList.add("victoria");
    $("#mensaje-resultado").textContent = "Completaste toda la ronda. ¡Bien jugado!";
  } else {
    titulo.textContent = "¡Derrota!";
    titulo.classList.add("derrota");
    $("#mensaje-resultado").textContent = "Te quedaste sin vidas. ¡Otra ronda y a la carga!";
  }
  $("#puntos-final").textContent = estado.puntos;
  $("#aciertos-final").textContent = `Acertaste ${estado.aciertos} de ${estado.preguntas.length} preguntas.`;
  mostrarPantalla("resultado");
}

/* ============================================================
   ENTRADA DE TECLADO
   ============================================================ */
const teclas = { a: false, s: false, d: false, w: false };

window.addEventListener("keydown", (e) => {
  const k = e.key.toLowerCase();
  if (k in teclas) { teclas[k] = true; e.preventDefault(); }
  if (k === " " || k === "enter") {
    if (estado.fase === "feedback" && estado.esperandoContinuar) {
      estado.esperandoContinuar = false;
      avanzar();
    }
    if (k === " ") e.preventDefault();
  }
});
window.addEventListener("keyup", (e) => {
  const k = e.key.toLowerCase();
  if (k in teclas) { teclas[k] = false; e.preventDefault(); }
});
$("#feedback").addEventListener("click", () => {
  if (estado.fase === "feedback" && estado.esperandoContinuar) {
    estado.esperandoContinuar = false;
    avanzar();
  }
});

/* ============================================================
   ACTUALIZAR (física + lógica) — sólo en fase "jugando"
   ============================================================ */
function clamp(v, min, max) { return v < min ? min : (v > max ? max : v); }

function actualizar(dt) {
  let dx = 0, dy = 0;
  if (teclas.a) dx -= 1;
  if (teclas.d) dx += 1;
  if (teclas.w) dy -= 1;
  if (teclas.s) dy += 1;
  jugador.moviendo = (dx !== 0 || dy !== 0);

  if (jugador.moviendo) {
    if (dx > 0) jugador.facing = "der";
    else if (dx < 0) jugador.facing = "izq";

    const largo = Math.hypot(dx, dy) || 1;
    const vel = VEL_REL * ALTO;        // velocidad en px/s, proporcional a la pantalla
    jugador.x += (dx / largo) * vel * dt;
    jugador.y += (dy / largo) * vel * dt;
    jugador.x = clamp(jugador.x, jugador.w / 2 + 6, ANCHO - jugador.w / 2 - 6);
    jugador.y = clamp(jugador.y, Y_TOP_JUEGO, ALTO - 4);

    jugador.pasoT += dt;
    if (jugador.pasoT >= PASO_MS / 1000) {
      jugador.pasoT = 0;
      jugador.pasoIdx = (jugador.pasoIdx + 1) % CICLO_PASOS.length;
    }
  } else {
    jugador.pasoT = 0;
    jugador.pasoIdx = 0;
  }

  const sobre = plataformaBajoLosPies();
  if (sobre === -1) {
    estado.platStanding = -1;
    estado.platTimer = 0;
  } else if (sobre === estado.platStanding) {
    estado.platTimer += dt;
    if (estado.platTimer >= SEG_PARA_RESPONDER) enviarRespuesta(sobre);
  } else {
    estado.platStanding = sobre;
    estado.platTimer = 0;
  }
}

function plataformaBajoLosPies() {
  const px = jugador.x, py = jugador.y;
  for (let i = 0; i < PLATAFORMAS.length; i++) {
    const p = PLATAFORMAS[i];
    if (px >= p.x && px <= p.x + p.w && py >= p.y && py <= p.y + p.h) return i;
  }
  return -1;
}

/* ============================================================
   DIBUJO
   ============================================================ */
function rrect(x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

// Dibuja texto centrado en (cx, cy), partiéndolo en varias líneas si no cabe.
// Requiere ctx.textAlign = "center" y ctx.textBaseline = "middle".
function textoEnvueltoCentrado(texto, cx, cy, maxW, lineH) {
  const palabras = String(texto).split(" ");
  let linea = "";
  const lineas = [];
  for (const palabra of palabras) {
    const prueba = linea ? linea + " " + palabra : palabra;
    if (ctx.measureText(prueba).width > maxW && linea) { lineas.push(linea); linea = palabra; }
    else linea = prueba;
  }
  if (linea) lineas.push(linea);
  const y0 = cy - ((lineas.length - 1) * lineH) / 2;
  lineas.forEach((l, i) => ctx.fillText(l, cx, y0 + i * lineH));
}

function dibujarFondo() {
  const f = IMG.fondo;
  if (f && f.complete && f.naturalWidth > 0) {
    const esc = Math.max(ANCHO / f.naturalWidth, ALTO / f.naturalHeight);   // "cover"
    const dw = f.naturalWidth * esc, dh = f.naturalHeight * esc;
    ctx.drawImage(f, (ANCHO - dw) / 2, (ALTO - dh) / 2, dw, dh);
  } else {
    const g = ctx.createLinearGradient(0, 0, 0, ALTO);
    g.addColorStop(0, "#bfe6f4"); g.addColorStop(1, "#eef9fd");
    ctx.fillStyle = g; ctx.fillRect(0, 0, ANCHO, ALTO);
  }
  // velo oscuro arriba (para que el HUD y el cuadro se lean bien)
  const gt = ctx.createLinearGradient(0, 0, 0, ALTO * 0.34);
  gt.addColorStop(0, "rgba(8,20,36,0.34)"); gt.addColorStop(1, "rgba(8,20,36,0)");
  ctx.fillStyle = gt; ctx.fillRect(0, 0, ANCHO, ALTO * 0.34);
  // velo oscuro abajo (detrás de las plataformas)
  const yb = PLAT_Y - 40;
  const gb = ctx.createLinearGradient(0, yb, 0, ALTO);
  gb.addColorStop(0, "rgba(8,20,36,0)"); gb.addColorStop(1, "rgba(8,20,36,0.34)");
  ctx.fillStyle = gb; ctx.fillRect(0, yb, ANCHO, ALTO - yb);
}

function dibujarCarriles() {
  for (let i = 0; i < PLATAFORMAS.length; i++) {
    const p = PLATAFORMAS[i];
    const x = p.x + p.w * 0.07, w = p.w * 0.86;
    ctx.fillStyle = "rgba(255,255,255,0.16)";
    ctx.fillRect(x, LANE_TOP, w, PLAT_Y - LANE_TOP);
    ctx.strokeStyle = "rgba(255,255,255,0.55)";
    ctx.lineWidth = 3;
    ctx.setLineDash([12, 14]);
    ctx.beginPath();
    ctx.moveTo(p.x + p.w / 2, LANE_TOP + 4);
    ctx.lineTo(p.x + p.w / 2, PLAT_Y - 4);
    ctx.stroke();
    ctx.setLineDash([]);
  }
}

function dibujarSalida() {
  ctx.fillStyle = "rgba(255,255,255,0.45)";
  ctx.beginPath();
  ctx.ellipse(X_INICIO, Y_INICIO, jugador.w * 0.55, jugador.w * 0.20, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.save();
  ctx.fillStyle = "rgba(255,255,255,0.95)";
  ctx.shadowColor = "rgba(0,0,0,0.6)"; ctx.shadowBlur = 6;
  ctx.font = "bold 13px 'Segoe UI', system-ui, sans-serif";
  ctx.textAlign = "center";
  ctx.fillText("SALIDA", X_INICIO, Y_INICIO + jugador.w * 0.20 + 16);
  ctx.restore();
}

// Cada plataforma (opción) tiene su propio color, para que no sean idénticas:
//   A = azul,  B = turquesa,  C = morado.  Si estás parado encima -> verde.
const ACENTOS = [
  { borde: "#2f6fa3", franja: "#3f86bf", tinte: "rgba(47,111,163,0.07)" },
  { borde: "#159b89", franja: "#1fb7a2", tinte: "rgba(21,155,137,0.07)" },
  { borde: "#8a57cf", franja: "#a06ee0", tinte: "rgba(138,87,207,0.08)" },
];
const ACENTO_ACTIVO = { borde: "#2ecc71", franja: "#2ecc71", tinte: "rgba(46,204,113,0.10)" };

function dibujarPlataformas() {
  const p = estado.preguntas[estado.indice];
  const RAD = 13;
  for (let i = 0; i < PLATAFORMAS.length; i++) {
    const pl = PLATAFORMAS[i];
    const activa = (estado.platStanding === i);
    const ac = activa ? ACENTO_ACTIVO : ACENTOS[i];

    // base blanca con sombra
    ctx.save();
    ctx.shadowColor = "rgba(0,0,0,0.28)"; ctx.shadowBlur = 12; ctx.shadowOffsetY = 4;
    rrect(pl.x, pl.y, pl.w, pl.h, RAD);
    ctx.fillStyle = "rgba(255,255,255,0.96)";
    ctx.fill();
    ctx.restore();

    // tinte del color de la card + (si está activa) relleno de progreso que crece desde la izquierda
    ctx.save();
    rrect(pl.x, pl.y, pl.w, pl.h, RAD);
    ctx.clip();
    ctx.fillStyle = ac.tinte;
    ctx.fillRect(pl.x, pl.y, pl.w, pl.h);
    if (activa) {
      const frac = clamp(estado.platTimer / SEG_PARA_RESPONDER, 0, 1);
      ctx.fillStyle = "rgba(46,204,113,0.20)";
      ctx.fillRect(pl.x, pl.y, pl.w * frac, pl.h);
    }
    // franja de color arriba (la "firma" de cada card)
    ctx.fillStyle = ac.franja;
    ctx.fillRect(pl.x, pl.y, pl.w, Math.max(6, pl.h * 0.085));
    ctx.restore();

    // borde
    rrect(pl.x, pl.y, pl.w, pl.h, RAD);
    ctx.lineWidth = activa ? 5 : 3;
    ctx.strokeStyle = ac.borde;
    ctx.stroke();

    const br = Math.max(12, Math.min(17, pl.h * 0.21));

    // badge con la letra (arriba-izquierda)
    ctx.beginPath();
    ctx.arc(pl.x + br + 9, pl.y + br + 7, br, 0, Math.PI * 2);
    ctx.fillStyle = ac.borde; ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.font = `bold ${Math.round(br * 1.1)}px 'Segoe UI', system-ui, sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(LETRAS[i], pl.x + br + 9, pl.y + br + 8);

    // número de cuenta atrás (arriba-derecha) cuando estás parado aquí
    if (activa) {
      const restan = Math.max(0, Math.ceil(SEG_PARA_RESPONDER - estado.platTimer));
      ctx.beginPath();
      ctx.arc(pl.x + pl.w - br - 9, pl.y + br + 7, br, 0, Math.PI * 2);
      ctx.fillStyle = "#2ecc71"; ctx.fill();
      ctx.fillStyle = "#ffffff";
      ctx.font = `bold ${Math.round(br * 1.1)}px 'Segoe UI', system-ui, sans-serif`;
      ctx.fillText(String(restan), pl.x + pl.w - br - 9, pl.y + br + 8);
    }

    // texto de la opción, centrado en la parte baja de la card
    ctx.fillStyle = "#14304f";
    const fs = Math.max(13, Math.min(21, pl.h * 0.23));
    ctx.font = `700 ${fs}px 'Segoe UI', system-ui, sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const opc = (p && p.opciones && p.opciones[i] != null) ? p.opciones[i] : "";
    textoEnvueltoCentrado(opc, pl.x + pl.w / 2, pl.y + pl.h * 0.62, pl.w - 22, fs + 5);
  }
  ctx.textBaseline = "alphabetic";
}

function dibujarPersonaje() {
  // sombra
  ctx.fillStyle = "rgba(8,20,36,0.28)";
  ctx.beginPath();
  ctx.ellipse(jugador.x, jugador.y, jugador.w * 0.36, jugador.w * 0.13, 0, 0, Math.PI * 2);
  ctx.fill();

  const img = spriteActual();
  if (img && img.complete && img.naturalWidth > 0) {
    ctx.imageSmoothingEnabled = true;
    ctx.drawImage(img, jugador.x - jugador.w / 2, jugador.y - jugador.h, jugador.w, jugador.h);
  } else {
    ctx.fillStyle = "#2f6fa3";
    ctx.fillRect(jugador.x - jugador.w * 0.25, jugador.y - jugador.h, jugador.w * 0.5, jugador.h);
  }
}

function dibujarPista() {
  if (estado.fase !== "jugando" || estado.platStanding !== -1) return;
  ctx.save();
  ctx.fillStyle = "rgba(255,255,255,0.95)";
  ctx.shadowColor = "rgba(0,0,0,0.6)"; ctx.shadowBlur = 6;
  ctx.font = "bold 16px 'Segoe UI', system-ui, sans-serif";
  ctx.textAlign = "center";
  ctx.fillText("Camina con A · S · D · W y párate sobre tu respuesta", ANCHO / 2, PLAT_Y - 16);
  ctx.restore();
}

function dibujar() {
  ctx.clearRect(0, 0, ANCHO, ALTO);
  dibujarFondo();
  dibujarCarriles();
  dibujarSalida();
  dibujarPlataformas();
  dibujarPersonaje();
  dibujarPista();
}

function spriteActual() {
  if (estado.fase !== "jugando" || !jugador.moviendo) return IMG["parado_" + jugador.facing];
  return IMG[CICLO_PASOS[jugador.pasoIdx] + "_" + jugador.facing];
}

/* ============================================================
   BUCLE PRINCIPAL
   ============================================================ */
let ultimoT = 0;
function bucle(t) {
  const dt = ultimoT ? Math.min((t - ultimoT) / 1000, 0.05) : 0;
  ultimoT = t;
  if (estado.fase === "jugando") actualizar(dt);
  if (estado.fase === "jugando" || estado.fase === "feedback") dibujar();
  requestAnimationFrame(bucle);
}

/* ============================================================
   ARRANQUE
   ============================================================ */
$("#btn-iniciar").addEventListener("click", iniciarJuego);
$("#btn-reiniciar").addEventListener("click", iniciarJuego);

cargarImagenes().then(() => {
  const btn = $("#btn-iniciar");
  btn.disabled = false;
  btn.textContent = "Iniciar";
  $("#aviso-carga").classList.add("oculto");
  mostrarPantalla("inicio");
});
