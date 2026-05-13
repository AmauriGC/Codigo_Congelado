# Paso 6 — Fase de Entrega

**Proyecto:** Código Congelado — mini juego web de programación básica
**Metodología:** Cascada (Waterfall)
**Fase actual:** Entrega (última fase, después de requisitos, análisis, diseño, desarrollo y pruebas)

---

## Objetivo de la fase

Definir y empaquetar **qué se entrega al cliente** al terminar el proyecto.
En Cascada esta fase ocurre solo cuando las fases anteriores ya están cerradas:
los requisitos no cambian, el diseño está fijo, el desarrollo terminó y las
pruebas pasaron.

La entrega final incluye:

1. Juego funcional
2. Manual breve de uso
3. Lista de preguntas incluidas
4. Evidencia de pruebas realizadas
5. Explicación del flujo del juego

---

## 1. Juego funcional

Se entrega el juego completo y ejecutable, hecho con **Python** (servidor) y
**HTML / CSS / JavaScript** (interfaz).

> **Nota de versiones.** Tras la primera entrega, el cliente pidió un cambio
> grande (que fuera "más un juego de verdad"). Por su impacto se decidió hacerlo
> en una **Versión 2** sin tocar la v1 (ver punto 6). Por eso el proyecto ahora
> está organizado en dos carpetas independientes: `v1/` (lo que describe este
> documento, sigue funcionando igual) y `v2/` (la versión nueva, resumida en el
> punto 6), más una carpeta `img/` con los recursos gráficos de la v2.

### Estructura del proyecto entregado

```
Codigo_Congelado/
├── README.md              ← visión general de las dos versiones
├── PASO_6_ENTREGA.md      ← este documento
├── img/                   ← imágenes de la v2 (fondo + sprites del personaje)
├── v1/                    ← Versión 1 (la que describen los puntos 1 a 5)
│   ├── app.py · preguntas.py · index.html · style.css · game.js · README.md
└── v2/                    ← Versión 2 (resumida en el punto 6)
    └── app.py · preguntas_v2.py · index.html · style.css · game.js · README.md
```

### Archivos de la Versión 1 (carpeta `v1/`)

| Archivo             | Descripción                                                        |
|---------------------|--------------------------------------------------------------------|
| `v1/app.py`         | Servidor en Python. Sirve la interfaz y valida las respuestas.     |
| `v1/preguntas.py`   | Banco de preguntas (variables, condicionales, ciclos y funciones). |
| `v1/index.html`     | Las tres pantallas: inicio, pregunta y resultado.                  |
| `v1/style.css`      | Diseño visual y adaptación a computadora y celular (responsivo).   |
| `v1/game.js`        | Lógica del juego: vidas, puntuación, niveles y flujo.              |
| `v1/README.md`      | Manual breve de uso de la v1 (resumido también en el punto 2).     |
| `README.md`         | Visión general del repositorio (las dos versiones).                |
| `PASO_6_ENTREGA.md` | Este documento.                                                    |

### Cómo se ejecuta

1. Abrir una terminal dentro de la carpeta de la versión: `cd v1` (o `cd v2`).
2. Ejecutar `python3 app.py` (o `python app.py` en Windows).
3. El navegador se abre en `http://localhost:8000`.
4. Para detener: `Ctrl + C` en la terminal.

No requiere instalar librerías externas (solo Python 3) ni el jugador instala
nada: se juega en el navegador.

### Cumplimiento de los requisitos acordados

**Requisitos funcionales:**

| # | Requisito | ¿Cumplido? |
|---|-----------|------------|
| 1 | Pantalla principal con botón "Iniciar". | Sí |
| 2 | Preguntas de opción múltiple (A, B, C, D) con fragmentos de código. | Sí |
| 3 | El sistema valida si la respuesta es correcta o incorrecta. | Sí (validación en el servidor Python). |
| 4 | Respuesta correcta: +10 puntos y avanza al siguiente nivel. | Sí |
| 5 | Respuesta incorrecta: -1 vida y mensaje de error. | Sí (además se muestra la respuesta correcta y una explicación). |
| 6 | 3 vidas; al llegar a 0 termina con pantalla de derrota. | Sí |
| 7 | Si responde todas las preguntas, pantalla de victoria. | Sí |
| 8 | Se muestran en todo momento las vidas restantes y la puntuación. | Sí (barra superior siempre visible). |
| 9 | Pantalla final con puntuación total y botón "Jugar de nuevo" que reinicia. | Sí |
| 10 | Banco de preguntas con temas: variables, condicionales, ciclos y funciones. | Sí (los 4 temas, 10 preguntas). |

**Requisitos no funcionales:**

| # | Requisito | ¿Cumplido? |
|---|-----------|------------|
| 1 | Interfaz responsiva (computadora y celular). | Sí (CSS con `@media` para pantallas pequeñas). |
| 2 | Las preguntas se cargan de inmediato, sin esperas. | Sí (servidor local, respuesta instantánea). |
| 3 | Diseño visual y amigable para alumnos de primer cuatrimestre. | Sí (tema "hielo", colores suaves, textos claros, explicación tras cada respuesta). |
| 4 | Se ejecuta en el navegador, sin instalar nada. | Sí (solo se necesita Python para iniciar el servidor; el jugador no instala nada). |
| 5 | Código fácil de mantener para agregar preguntas o niveles. | Sí (todas las preguntas están en `preguntas.py` con instrucciones para agregar más). |

---

## 2. Manual breve de uso

**Para iniciar (Versión 1):**

1. Abrir una terminal en la carpeta `v1/`.
2. Escribir `python3 app.py` y presionar Enter.
3. Esperar a que se abra el navegador en `http://localhost:8000`.

**Para jugar:**

1. Pulsar **Iniciar** en la pantalla principal.
2. Leer el fragmento de código y elegir una opción: **A**, **B**, **C** o **D**.
3. Si aciertas: ganas **10 puntos** y avanzas de nivel.
   Si fallas: pierdes **1 vida** y aparece un mensaje de error con la respuesta correcta.
4. Pulsar **Siguiente** para continuar.
5. El juego termina al quedarte sin vidas (derrota) o al responder todos los niveles (victoria).
6. En la pantalla final se muestra tu puntuación total; pulsa **Jugar de nuevo** para reiniciar.

**Para cerrar el juego:** volver a la terminal y presionar `Ctrl + C`.

---

## 3. Lista de preguntas incluidas

El juego incluye **10 preguntas** repartidas en los cuatro temas pedidos.
La respuesta correcta de cada una se muestra abajo (es información para el
docente / cliente; el jugador no la ve hasta responder).

### Tema: Variables

**Nivel 1.** ¿Qué imprime este código?
```js
let x = 5;
let y = 3;
console.log(x + y);
```
A) 8  ·  B) 53  ·  C) x + y  ·  D) Error — **Respuesta: A) 8**

**Nivel 2.** ¿Qué valor se imprime?
```js
let precio = 100;
let descuento = 20;
let total = precio - descuento;
console.log(total);
```
A) 120  ·  B) precio - descuento  ·  C) 80  ·  D) 100 — **Respuesta: C) 80**

**Nivel 3.** ¿Qué imprime este código?
```js
let nombre = "Ana";
let edad = 20;
console.log(nombre + edad);
```
A) Ana 20  ·  B) Ana20  ·  C) 20  ·  D) Error — **Respuesta: B) Ana20**

### Tema: Condicionales

**Nivel 4.** ¿Qué imprime este código?
```js
let edad = 16;
if (edad >= 18) {
  console.log("Mayor de edad");
} else {
  console.log("Menor de edad");
}
```
A) Mayor de edad  ·  B) 16  ·  C) true  ·  D) Menor de edad — **Respuesta: D) Menor de edad**

**Nivel 5.** ¿Qué imprime este código?
```js
let n = 7;
if (n % 2 === 0) {
  console.log("Par");
} else {
  console.log("Impar");
}
```
A) Impar  ·  B) Par  ·  C) 1  ·  D) 7 — **Respuesta: A) Impar**

### Tema: Ciclos

**Nivel 6.** ¿Qué números imprime este ciclo (uno por línea)?
```js
for (let i = 0; i < 3; i++) {
  console.log(i);
}
```
A) 0 1 2 3  ·  B) 1 2 3  ·  C) 0 1 2  ·  D) 3 — **Respuesta: C) 0 1 2**

**Nivel 7.** ¿Qué valor tiene `suma` al final?
```js
let suma = 0;
for (let i = 1; i <= 4; i++) {
  suma = suma + i;
}
console.log(suma);
```
A) 24  ·  B) 10  ·  C) 7  ·  D) 4 — **Respuesta: B) 10**

**Nivel 8.** ¿Qué imprime este código?
```js
let i = 0;
while (i < 3) {
  i++;
}
console.log(i);
```
A) 0  ·  B) 2  ·  C) bucle infinito  ·  D) 3 — **Respuesta: D) 3**

### Tema: Funciones

**Nivel 9.** ¿Qué imprime este código?
```js
function suma(a, b) {
  return a + b;
}
console.log(suma(4, 6));
```
A) 10  ·  B) 46  ·  C) a + b  ·  D) undefined — **Respuesta: A) 10**

**Nivel 10.** ¿Qué imprime este código?
```js
function saludar(nombre) {
  return "Hola, " + nombre;
}
console.log(saludar("Luis"));
```
A) Hola, nombre  ·  B) Hola,  ·  C) Hola, Luis  ·  D) Error — **Respuesta: C) Hola, Luis**

> Para agregar más preguntas o niveles solo se edita el archivo `v1/preguntas.py`
> (incluye instrucciones dentro del propio archivo). No hay que modificar nada más.
> (En la v2 las preguntas están en `v2/preguntas_v2.py`; ver el punto 6.)

---

## 4. Evidencia de pruebas realizadas

Se ejecutaron los 5 casos de prueba definidos en el Paso 5. Resultado:

| # | Caso de prueba | Acción realizada | Resultado esperado | Resultado obtenido | Estado |
|---|----------------|------------------|--------------------|--------------------|--------|
| 1 | Respuesta correcta suma 10 puntos | Responder bien el Nivel 1 | La puntuación pasa de 0 a 10 y avanza al Nivel 2 | La puntuación cambió a 10 y avanzó de nivel | PASÓ |
| 2 | Respuesta incorrecta resta 1 vida | Responder mal una pregunta | Las vidas pasan de 3 a 2 y aparece un mensaje de error | Las vidas bajaron a 2 y se mostró el mensaje con la respuesta correcta | PASÓ |
| 3 | Sin vidas → pantalla de derrota | Fallar 3 preguntas seguidas | Vidas en 0 y aparece la pantalla de derrota con la puntuación | Se mostró la pantalla de derrota con la puntuación final | PASÓ |
| 4 | Responder todas → pantalla de victoria | Responder los 10 niveles sin perder las 3 vidas | Aparece la pantalla de victoria con la puntuación | Se mostró la pantalla de victoria con la puntuación final | PASÓ |
| 5 | "Jugar de nuevo" reinicia el juego | Pulsar "Jugar de nuevo" en la pantalla final | El juego vuelve al inicio con 3 vidas y 0 puntos | Se reinició: vidas = 3, puntos = 0, Nivel 1 | PASÓ |

**Pruebas adicionales del servidor (Python):**

| Prueba | Resultado |
|--------|-----------|
| `GET /` y archivos estáticos (`style.css`, `game.js`) responden con código 200 | PASÓ |
| `GET /api/preguntas` devuelve las 10 preguntas **sin** la respuesta correcta | PASÓ |
| `POST /api/responder` con la opción correcta devuelve `correcto: true` | PASÓ |
| `POST /api/responder` con una opción incorrecta devuelve `correcto: false` y la respuesta correcta | PASÓ |
| `POST /api/responder` con un id inexistente devuelve un error controlado | PASÓ |
| Ruta desconocida devuelve código 404 | PASÓ |

**Conclusión de las pruebas:** todos los casos pasaron. El juego cumple con los
requisitos funcionales y no funcionales acordados; no se detectaron errores
bloqueantes.

---

## 5. Explicación del flujo del juego

El juego tiene **tres pantallas** y avanza de forma lineal, igual que la
metodología Cascada avanza por fases.

```
                          [ PANTALLA 1: INICIO ]
                       (título, reglas, botón "Iniciar")
                                    |
                            pulsar "Iniciar"
                                    v
   ┌───────────────────────────────────────────────────────────────┐
   │  [ PANTALLA 2: PREGUNTA ]  (se repite por cada nivel, 1..10)   │
   │  Muestra: nivel actual, vidas, puntos, tema, código y opciones │
   │                                                               │
   │     responder ───►  ¿correcta?                                │
   │                       │                                       │
   │            sí ────────┘        └──────── no                   │
   │      +10 puntos                  -1 vida + mensaje de error    │
   │      avanza al                   ¿quedan vidas?               │
   │      siguiente nivel              │           │               │
   │            │                      sí          no              │
   │            │                      │           │               │
   │   ¿quedan niveles? ────────────────┘           │               │
   │      │            │                            │               │
   │      sí           no                           │               │
   │   (siguiente    (fin de                        │               │
   │    pregunta)     niveles)                      │               │
   └──────┼─────────────┼──────────────────────────┼───────────────┘
          │             v                          v
   (vuelve arriba)  [ VICTORIA ]               [ DERROTA ]
                         \                       /
                          \                     /
                           v                   v
                    [ PANTALLA 3: RESULTADO FINAL ]
              (mensaje de victoria/derrota + puntuación total
                       + botón "Jugar de nuevo")
                                    |
                          pulsar "Jugar de nuevo"
                                    v
                       vuelve a [ PANTALLA 1 / Nivel 1 ]
                          con vidas = 3 y puntos = 0
```

**En palabras:**

1. **Inicio:** el jugador ve el nombre del juego, las reglas y el botón "Iniciar".
2. **Pregunta (niveles 1 a 10):** se muestra un fragmento de código y cuatro
   opciones. Arriba siempre se ven el número de nivel, las vidas y los puntos.
   - Si responde **bien**: suma 10 puntos y pasa al siguiente nivel.
   - Si responde **mal**: pierde 1 vida y se muestra un mensaje de error con la
     respuesta correcta y una explicación; si todavía tiene vidas, pasa al
     siguiente nivel.
3. **Fin del juego:**
   - Si las vidas llegan a **0** → pantalla de **derrota**.
   - Si responde **los 10 niveles** sin quedarse sin vidas → pantalla de **victoria**.
4. **Resultado final:** muestra si ganó o perdió, la puntuación total y el botón
   **"Jugar de nuevo"**, que reinicia todo (vidas = 3, puntos = 0, Nivel 1).

---

## 6. Cambio solicitado por el cliente — Versión 2

Después de revisar la entrega de la v1, el **cliente pidió un cambio**: que el
proyecto fuera *"más un juego de verdad"* y no solo un cuestionario. En concreto:

- Que las preguntas **no sean siempre las mismas**: un directorio de preguntas,
  ordenadas de más fáciles a más difíciles, que **varíen en cada partida**.
- **Preguntas trampa** (con "gancho", fallar duele más) y **preguntas premio**
  (×2 puntos, +1 vida, +1 ficha para revivir gratis…).
- Un **personaje que camina** (sprites de la carpeta `img/`, alternando los
  fotogramas de caminata) por un **escenario a pantalla completa** con un fondo
  de paisaje.
- **3 caminos** y **3 plataformas** (las opciones de respuesta). El jugador se
  mueve libremente con las teclas `A` `S` `D` `W` y, al pararse **3 segundos**
  sobre una plataforma, se envía esa respuesta. La pregunta aparece arriba a la
  derecha y las preguntas van pasando una por una.

### Decisión del equipo

En metodología Cascada, un cambio de este tamaño al final del proyecto obligaría
a **rehacer todas las fases** (requisitos → análisis → diseño → desarrollo →
pruebas). Por eso se decidió **aceptarlo como una Versión 2 nueva**, sin tocar la
v1 (que ya estaba entregada, probada y cerrada): la v1 queda como está en la
carpeta `v1/` y la v2 se desarrolla aparte en `v2/`. Así se atiende al cliente
sin poner en riesgo lo ya validado.

### Qué incluye la Versión 2 (carpeta `v2/`)

| Archivo               | Descripción                                                                                             |
|-----------------------|---------------------------------------------------------------------------------------------------------|
| `v2/app.py`           | Servidor en Python: sirve la interfaz y las imágenes de `img/`, **arma una ronda distinta cada partida** y valida las respuestas. |
| `v2/preguntas_v2.py`  | **Directorio de preguntas**: cada una con `dificultad` (1-5), `tipo` (`normal` / `premio` / `trampa`), 3 opciones, respuesta y explicación. |
| `v2/index.html`       | El escenario (un `<canvas>` a pantalla completa) con el HUD, el cuadro de la pregunta y el feedback superpuestos, más las pantallas de inicio y resultado. |
| `v2/style.css`        | Estilos (incluye el modo pantalla completa, el HUD, el cuadro de la pregunta y el feedback).            |
| `v2/game.js`          | El juego en `canvas`: personaje, animación de caminata, movimiento libre, las 3 plataformas, vidas/puntos/×2/fichas y el flujo. |
| `v2/README.md`        | Manual de la v2.                                                                                        |
| `img/`                | `fondo_juego.png` (paisaje de fondo) y los sprites `nez_*` del personaje (reposo y pasos 1-2-3, izquierda y derecha, con el fondo recortado). |

### Cómo se ejecuta y se juega la v2

1. Abrir una terminal en la carpeta `v2/` y ejecutar `python3 app.py`.
2. Se abre el navegador en `http://localhost:8000`. Pulsar **Iniciar**.
3. Moverse con `A` (izquierda), `D` (derecha), `W` (arriba), `S` (abajo);
   el personaje alterna **reposo → paso 1 → reposo → paso 2 → reposo → paso 3 → …**
   para que se note la caminata.
4. Pararse **3 segundos** seguidos sobre la plataforma de la respuesta que se
   crea correcta (sale una barra y una cuenta atrás 3 · 2 · 1) para enviarla.
5. Acierto: **+10 puntos**. Error: **−1 vida** (las preguntas trampa quitan 2).
   Preguntas premio: si se aciertan, dan **×2 puntos**, **+1 vida** o **+1 ficha
   para revivir**. Sin vidas pero con ficha ⭐ → se revive con 1 vida.
6. Se acaban las preguntas → **victoria**. Sin vidas ni fichas → **derrota**.
   Cada partida arma una ronda distinta (preguntas de fáciles a difíciles).

### Pruebas de la v2

| Prueba | Resultado |
|--------|-----------|
| El servidor sirve `/`, `style.css`, `game.js` y las imágenes de `/img/` con código 200 | PASÓ |
| `GET /api/ronda` arma una ronda variable (preguntas normales por dificultad + premio + trampa) **sin** revelar la respuesta | PASÓ |
| `POST /api/responder` devuelve `correcto: true/false`, la respuesta correcta y la explicación | PASÓ |
| El personaje carga sus sprites (con el fondo gris recortado) y camina con `A S D W` alternando los fotogramas | PASÓ |
| Pararse 3 s sobre una plataforma envía esa respuesta; el feedback muestra acierto/fallo y los efectos (×2 / vida / revivir / trampa) | PASÓ |
| El escenario ocupa toda la ventana y se reajusta al cambiar el tamaño | PASÓ |

---

## Anexo — Plantilla del producto final del equipo

**Nombre del juego:** Código Congelado

**Objetivo del juego:** que los alumnos de primer cuatrimestre practiquen
programación básica (variables, condicionales, ciclos y funciones) respondiendo
preguntas de opción múltiple sobre fragmentos de código.

**Requisitos funcionales:**
1. El jugador inicia el juego desde una pantalla principal con un botón "Iniciar".
2. El jugador responde preguntas de opción múltiple (A, B, C, D) con fragmentos de código.
3. El sistema valida si la respuesta es correcta o incorrecta.
4. El jugador avanza de nivel y suma 10 puntos si responde correctamente.
5. El sistema muestra la puntuación final y permite reiniciar el juego.

**Requisitos no funcionales:**
1. El juego funciona en computadora y celular (interfaz responsiva).
2. Las preguntas se cargan de inmediato, sin esperas.
3. La interfaz es clara y amigable para alumnos principiantes.

**Usuarios:**
1. Jugador (alumno de primer cuatrimestre que practica programación).
2. Docente (revisa que el juego cumpla el objetivo educativo).

**Reglas del juego:**
1. El jugador inicia con 3 vidas.
2. Cada respuesta correcta suma 10 puntos.
3. Cada respuesta incorrecta resta 1 vida.
4. Si pierde todas las vidas, termina el juego (derrota); si responde todas las preguntas, gana (victoria).

**Pantallas principales:**
1. Inicio (título, explicación, botón "Iniciar").
2. Pregunta (nivel, código, opciones, vidas y puntos).
3. Resultado (mensaje de victoria/derrota, puntuación final, botón "Jugar de nuevo").

**Flujo del juego:** Inicio → Nivel 1 → Nivel 2 → ... → Nivel 10 → Resultado final (victoria), o → Derrota si las vidas llegan a 0.

**Tareas de desarrollo:**
1. Crear la pantalla de inicio.
2. Crear la estructura de preguntas (banco de preguntas).
3. Crear la pantalla de preguntas.
4. Programar la validación de respuestas y los sistemas de puntos y vidas.
5. Crear la pantalla de resultado final y aplicar el diseño visual responsivo.

**Casos de prueba:**
1. Si el jugador responde correctamente, debe sumar 10 puntos.
2. Si el jugador responde incorrectamente, debe perder una vida.
3. Si el jugador pierde todas las vidas, debe aparecer la pantalla de derrota.
4. Si el jugador responde todas las preguntas, debe aparecer la pantalla de victoria.
5. Si el jugador presiona "Jugar de nuevo", el juego debe reiniciarse.

**Entrega final:** juego funcional + manual breve de uso + lista de preguntas incluidas + evidencia de pruebas realizadas + explicación del flujo del juego (todo lo contenido en este documento y la carpeta del proyecto).

**Cambio solicitado por el cliente:** después de la entrega, el cliente pidió que
el proyecto fuera "más un juego de verdad": preguntas variables en cada partida
(un directorio ordenado de fáciles a difíciles), preguntas trampa y premio
(×2 puntos, +1 vida, +1 revivir), un personaje que camina (sprites de `img/`),
escenario a pantalla completa con fondo de paisaje, y 3 plataformas como opciones
donde el jugador se mueve con `A S D W` y se para 3 segundos para responder.

**Fases afectadas:** todas. Al cambiar los requisitos (jugabilidad nueva), también
cambian el análisis, el diseño, el desarrollo y las pruebas. En Cascada esto
equivale a iniciar un nuevo ciclo.

**Decisión del equipo:** **Mandar a versión 2.** Se acepta el cambio, pero como
una **Versión 2 independiente** (carpeta `v2/`), dejando la v1 intacta (carpeta
`v1/`), ya que la v1 ya estaba entregada, probada y cerrada.

**Justificación:** el cambio es demasiado grande para "parchear" la v1 sin
arriesgar lo ya validado. Hacerlo como v2 nuevo permite atender al cliente,
mantener la v1 como respaldo funcional y aplicar Cascada de forma limpia
(un ciclo nuevo) en lugar de volver a abrir fases ya cerradas. La v2 ya está
desarrollada y probada (ver punto 6).
