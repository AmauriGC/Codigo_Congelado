# Código Congelado · v1

> Versión 1 del proyecto: el juego "clásico" de preguntas (pantallas inicio →
> pregunta → resultado). La versión jugable con personaje y escenario está en la
> carpeta [`../v2`](../v2). Esta carpeta es independiente de la v2.

Mini juego web para practicar programación básica (variables, condicionales, ciclos y funciones).
Hecho con Python (solo librería estándar) + HTML / CSS / JavaScript.

## Requisitos

- Tener instalado **Python 3** (cualquier versión 3.7 o superior).
- Un navegador web (Chrome, Firefox, Edge, etc.).
- No hay que instalar ninguna librería extra.

## Cómo ejecutar el juego

1. Abre una terminal **dentro de esta carpeta** (`v1`).
2. Ejecuta:

   ```bash
   python3 app.py
   ```

   (En Windows puede ser `python app.py`.)

3. Se abrirá el navegador en `http://localhost:8000`.
   Si no se abre solo, copia esa dirección en tu navegador.
4. Para detener el juego: vuelve a la terminal y presiona `Ctrl + C`.

## Cómo jugar

1. En la pantalla de inicio pulsa **Iniciar**.
2. Lee el fragmento de código y elige la opción **A**, **B**, **C** o **D**.
3. Cada acierto suma **10 puntos**; cada error te quita **1 vida** (empiezas con 3).
4. Después de responder verás si acertaste y una breve explicación; pulsa **Siguiente**.
5. El juego termina cuando:
   - te quedas sin vidas → pantalla de **derrota**, o
   - respondes todos los niveles → pantalla de **victoria**.
6. En la pantalla final pulsa **Jugar de nuevo** para reiniciar.

## Estructura de archivos

| Archivo            | Para qué sirve                                                        |
|--------------------|-----------------------------------------------------------------------|
| `app.py`           | Servidor en Python: sirve la página y valida las respuestas.          |
| `preguntas.py`     | Banco de preguntas. **Aquí se agregan más preguntas o niveles.**      |
| `index.html`       | Estructura de las tres pantallas (inicio, pregunta, resultado).       |
| `style.css`        | Diseño visual y adaptación a celular (responsivo).                    |
| `game.js`          | Lógica del juego en el navegador (vidas, puntos, niveles, flujo).     |
| `README.md`        | Este manual.                                                          |
| `PASO_6_ENTREGA.md`| Documento de la fase de entrega (metodología Cascada).               |

## Cómo agregar más preguntas

Abre `preguntas.py`, copia uno de los bloques de la lista `PREGUNTAS` y cambia
los valores (`id` único, `nivel`, `tema`, `pregunta`, `codigo`, `opciones`,
`respuesta` y `explicacion`). No hay que tocar ningún otro archivo.
