# Código Congelado · v2 — "el juego de verdad"

Versión jugable: caminas con un personaje (sprites de `../img`), te paras
sobre la respuesta que crees correcta y el juego te dice si acertaste.

## Cómo ejecutar

1. Abre una terminal **dentro de esta carpeta** (`v2`).
2. Ejecuta:

   ```bash
   python3 app.py
   ```
   (En Windows puede ser `python app.py`.)

3. Se abrirá el navegador en `http://localhost:8000`.
   Si no se abre solo, copia esa dirección.
4. Para detener: vuelve a la terminal y pulsa `Ctrl + C`.

No hace falta instalar nada: solo Python 3 (librería estándar).
Las imágenes se cargan desde `../img` (la carpeta `img` que está junto a esta):
`fondo_juego.png` (paisaje de fondo) y los sprites `nez_*` del personaje
(a esos sprites se les quitó el fondo gris `#D9DEE2` para que se vea sólo
el dibujo).

## Cómo jugar

- **Muévete** con `A` (izquierda), `D` (derecha), `W` (arriba), `S` (abajo).
  Puedes moverte libremente por todo el escenario; el personaje alterna los
  frames `paso 1 → paso 2 → paso 3` para que parezca que camina.
- Arriba a la **derecha** aparece el cuadro con la pregunta y el código.
- Abajo hay **3 plataformas** = las 3 opciones (A, B, C).
- **Párate 3 segundos** seguidos sobre una plataforma para enviar esa
  respuesta (verás una barra que se llena y una cuenta atrás 3 · 2 · 1).
- Acierto: **+10 puntos**. Error: **−1 vida** (empiezas con 3).
- **Preguntas premio ★**: si las aciertas ganas un bonus —
  `×2 puntos` en tu próximo acierto, `+1 vida`, o `+1 ficha para revivir`.
- **Preguntas trampa ⚠️**: tienen "gancho"; si fallas pierdes **2 vidas**.
- Si te quedas sin vidas pero tienes una **ficha ⭐**, revives con 1 vida.
- Cada partida arma una **ronda distinta**: las preguntas van de fáciles a
  difíciles, pero cambian cada vez.
- Terminas la ronda → **victoria**. Te quedas sin vidas ni fichas → **derrota**.

## Archivos

| Archivo            | Para qué sirve                                                       |
|--------------------|----------------------------------------------------------------------|
| `app.py`           | Servidor Python: sirve la página y las imágenes, arma la ronda y valida respuestas. |
| `preguntas_v2.py`  | **Directorio de preguntas.** Aquí se agregan/editan preguntas (normales, premio, trampa). |
| `index.html`       | Pantallas (inicio, juego, resultado) y los recuadros sobre el lienzo. |
| `style.css`        | Estilos (incluye HUD, cuadro de pregunta y feedback).               |
| `game.js`          | El juego en `<canvas>`: personaje, movimiento, plataformas, lógica.  |

## Agregar preguntas

Abre `preguntas_v2.py`, copia un bloque de la lista `PREGUNTAS`, ponle un
`id` nuevo y cambia los valores (`dificultad` 1‑5, `tipo`, `tema`, `pregunta`,
`codigo`, `opciones` — exactamente **3**, `respuesta` 0/1/2, `explicacion`;
en las `premio` además `premio`: `"x2"` / `"vida"` / `"revivir"`).
No hay que tocar ningún otro archivo: aparecerá sola en futuras rondas.
