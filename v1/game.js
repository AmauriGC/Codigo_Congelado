"use strict";

/* ============================================================
   Código Congelado — lógica del juego (lado del navegador)

   Resumen del flujo:
   Inicio  ->  Pregunta 1  ->  Pregunta 2  ->  ...  ->  Resultado

   Reglas:
   - El jugador empieza con 3 vidas y 0 puntos.
   - Respuesta correcta:   +10 puntos y avanza al siguiente nivel.
   - Respuesta incorrecta: -1 vida, mensaje de error y avanza al siguiente nivel.
   - Si las vidas llegan a 0  ->  pantalla de DERROTA.
   - Si responde todos los niveles  ->  pantalla de VICTORIA.
   ============================================================ */

// ---------------- Constantes del juego ----------------
const VIDAS_INICIALES = 3;
const PUNTOS_POR_ACIERTO = 10;
const LETRAS = ["A", "B", "C", "D"];

// ---------------- Estado del juego ----------------
const estado = {
  preguntas: [],   // se llena al cargar desde el servidor
  indice: 0,       // qué pregunta se está mostrando (0, 1, 2, ...)
  vidas: VIDAS_INICIALES,
  puntos: 0,
  aciertos: 0,
  bloqueado: false, // true mientras se procesa una respuesta (evita responder dos veces)
};

// ---------------- Atajos al DOM ----------------
const $ = (selector) => document.querySelector(selector);

const pantallas = {
  inicio: $("#pantalla-inicio"),
  pregunta: $("#pantalla-pregunta"),
  resultado: $("#pantalla-resultado"),
};

// ---------------- Cambiar de pantalla ----------------
function mostrarPantalla(nombre) {
  Object.values(pantallas).forEach((p) => p.classList.remove("activa"));
  pantallas[nombre].classList.add("activa");
}

// ---------------- Cargar preguntas desde el servidor (Python) ----------------
async function cargarPreguntas() {
  try {
    const respuesta = await fetch("/api/preguntas");
    const datos = await respuesta.json();
    estado.preguntas = datos.preguntas || [];
  } catch (error) {
    estado.preguntas = [];
    alert(
      "No se pudieron cargar las preguntas.\n\n" +
      "Asegúrate de iniciar el juego con 'python3 app.py' y de abrirlo " +
      "desde http://localhost:8000 (no abriendo el archivo index.html directamente)."
    );
  }
}

// ---------------- Iniciar o reiniciar el juego ----------------
function iniciarJuego() {
  if (estado.preguntas.length === 0) {
    alert("Todavía no hay preguntas cargadas. Recarga la página.");
    return;
  }
  estado.indice = 0;
  estado.vidas = VIDAS_INICIALES;
  estado.puntos = 0;
  estado.aciertos = 0;
  estado.bloqueado = false;
  mostrarPantalla("pregunta");
  mostrarPreguntaActual();
}

// ---------------- Actualizar la barra de estado (nivel / vidas / puntos) ----------------
function actualizarBarraEstado() {
  const total = estado.preguntas.length;
  $("#nivel-info").textContent = `Nivel ${estado.indice + 1} de ${total}`;

  const llenas = "❤️".repeat(estado.vidas);            // ❤️
  const vacias = "🤍".repeat(VIDAS_INICIALES - estado.vidas); // 🤍
  $("#vidas-info").textContent = `Vidas: ${llenas}${vacias}`;

  $("#puntos-info").textContent = `Puntos: ${estado.puntos}`;
}

// ---------------- Mostrar la pregunta actual ----------------
function mostrarPreguntaActual() {
  estado.bloqueado = false;
  actualizarBarraEstado();

  const p = estado.preguntas[estado.indice];
  $("#tema-info").textContent = p.tema;
  $("#texto-pregunta").textContent = p.pregunta;
  $("#codigo-pregunta").querySelector("code").textContent = p.codigo;

  // Ocultar la retroalimentación de la pregunta anterior
  const retro = $("#retro");
  retro.classList.add("oculto");
  retro.classList.remove("exito", "fallo");

  // Crear los botones de opciones A / B / C / D
  const contenedor = $("#opciones");
  contenedor.innerHTML = "";
  LETRAS.forEach((letra) => {
    if (!(letra in p.opciones)) return;
    const boton = document.createElement("button");
    boton.className = "opcion";
    boton.dataset.letra = letra;
    boton.innerHTML = `<span class="letra">${letra})</span>${escaparHtml(p.opciones[letra])}`;
    boton.addEventListener("click", () => responder(letra, boton));
    contenedor.appendChild(boton);
  });
}

// Pequeña ayuda para no romper el HTML si una opción trae < o &
function escaparHtml(texto) {
  const div = document.createElement("div");
  div.textContent = texto;
  return div.innerHTML;
}

// ---------------- Procesar la respuesta del jugador ----------------
async function responder(letra, botonElegido) {
  if (estado.bloqueado) return;
  estado.bloqueado = true;

  const p = estado.preguntas[estado.indice];

  let resultado;
  try {
    const respuesta = await fetch("/api/responder", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ id: p.id, opcion: letra }),
    });
    resultado = await respuesta.json();
  } catch (error) {
    estado.bloqueado = false;
    alert("Hubo un problema de conexión con el servidor. Inténtalo otra vez.");
    return;
  }

  // Desactivar todos los botones y marcar la correcta / la incorrecta elegida
  document.querySelectorAll(".opcion").forEach((b) => {
    b.disabled = true;
    if (b.dataset.letra === resultado.respuesta_correcta) {
      b.classList.add("correcta");
    } else if (b === botonElegido) {
      b.classList.add("incorrecta");
    }
  });

  // Mostrar retroalimentación y actualizar vidas / puntos
  const retro = $("#retro");
  retro.classList.remove("oculto");

  if (resultado.correcto) {
    estado.puntos += PUNTOS_POR_ACIERTO;
    estado.aciertos += 1;
    retro.classList.add("exito");
    $("#retro-texto").textContent = `¡Correcto!  +${PUNTOS_POR_ACIERTO} puntos`;
  } else {
    estado.vidas -= 1;
    retro.classList.add("fallo");
    $("#retro-texto").textContent =
      `Incorrecto. La respuesta correcta era: ${resultado.respuesta_correcta}) ` +
      `${resultado.texto_correcto}   (pierdes 1 vida)`;
  }
  $("#retro-explicacion").textContent = resultado.explicacion || "";
  actualizarBarraEstado();

  // Decidir el texto del botón "Siguiente" según lo que viene después
  const esUltimaPregunta = estado.indice >= estado.preguntas.length - 1;
  const botonSiguiente = $("#btn-siguiente");
  if (estado.vidas <= 0 || esUltimaPregunta) {
    botonSiguiente.textContent = "Ver resultado";
  } else {
    botonSiguiente.textContent = "Siguiente";
  }
}

// ---------------- Avanzar a la siguiente pregunta (o al resultado) ----------------
function avanzar() {
  // Si se quedó sin vidas: derrota
  if (estado.vidas <= 0) {
    terminarJuego(false);
    return;
  }
  estado.indice += 1;
  // Si ya respondió todas las preguntas: victoria
  if (estado.indice >= estado.preguntas.length) {
    terminarJuego(true);
    return;
  }
  mostrarPreguntaActual();
}

// ---------------- Pantalla de resultado final ----------------
function terminarJuego(gano) {
  mostrarPantalla("resultado");

  const titulo = $("#titulo-resultado");
  titulo.classList.remove("victoria", "derrota");

  if (gano) {
    titulo.textContent = "¡Victoria!";
    titulo.classList.add("victoria");
    $("#mensaje-resultado").textContent =
      "Completaste todos los niveles de Código Congelado. ¡Bien hecho!";
  } else {
    titulo.textContent = "¡Derrota!";
    titulo.classList.add("derrota");
    $("#mensaje-resultado").textContent =
      "Te quedaste sin vidas. No te rindas: ¡inténtalo de nuevo!";
  }

  $("#puntos-final").textContent = estado.puntos;
  $("#aciertos-final").textContent =
    `Respondiste correctamente ${estado.aciertos} de ${estado.preguntas.length} preguntas.`;
}

// ---------------- Conectar los botones ----------------
$("#btn-iniciar").addEventListener("click", iniciarJuego);
$("#btn-reiniciar").addEventListener("click", iniciarJuego);
$("#btn-siguiente").addEventListener("click", avanzar);

// ---------------- Arranque ----------------
cargarPreguntas().then(() => mostrarPantalla("inicio"));
