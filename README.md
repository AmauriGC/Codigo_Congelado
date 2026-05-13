# Código Congelado ❄️

Juego educativo para practicar **programación básica** (variables, condicionales,
ciclos y funciones) respondiendo preguntas sobre fragmentos de código.
Hecho con **Python** (solo librería estándar) + **HTML / CSS / JavaScript**.
No hace falta instalar nada: solo Python 3 y un navegador.

El proyecto tiene **dos versiones**, cada una en su propia carpeta e independiente
de la otra:

| Carpeta | Qué es | Cómo se juega |
|---|---|---|
| [`v1/`](v1) | **Versión 1 — el quiz clásico.** Tres pantallas: inicio → pregunta → resultado. 10 preguntas fijas de opción múltiple (A/B/C/D), 3 vidas, +10 puntos por acierto. | Lees el código y haces clic en una opción. |
| [`v2/`](v2) | **Versión 2 — "el juego de verdad".** Un personaje (sprites pixel-art) camina por un escenario nevado a pantalla completa; arriba a la derecha aparece la pregunta y abajo hay 3 plataformas con las opciones. Cada partida arma una ronda distinta (preguntas de fáciles a difíciles), e incluye **preguntas premio** (×2 puntos, +1 vida, +1 ficha para revivir) y **preguntas trampa** (fallar cuesta 2 vidas). | Te mueves con `A` `S` `D` `W` y te paras 3 segundos sobre la respuesta para enviarla. |
| [`img/`](img) | Recursos gráficos de la v2: `fondo_juego.png` (paisaje) y los sprites `nez_*` del personaje (caminata y pose en reposo, sin fondo). | — |

## Cómo ejecutar

Cada versión trae su propio servidor. Abre una terminal en la carpeta de la
versión que quieras jugar y ejecútala:

```bash
# Versión 1
cd v1
python3 app.py        # (en Windows puede ser:  python app.py)

# Versión 2
cd v2
python3 app.py
```

Se abrirá el navegador en `http://localhost:8000` (si el puerto está ocupado,
usa el siguiente: 8001, 8002, …). Para detener el juego: `Ctrl + C` en la terminal.

> Cada carpeta tiene su propio `README.md` con las instrucciones y reglas
> detalladas: [`v1/README.md`](v1/README.md) y [`v2/README.md`](v2/README.md).

## Estructura del repositorio

```
Codigo_Congelado/
├── README.md              ← este archivo (visión general)
├── PASO_6_ENTREGA.md      ← documento de la fase de entrega (metodología Cascada)
├── img/                   ← imágenes que usa la v2 (fondo + sprites del personaje)
├── v1/                    ← Versión 1 (quiz clásico)
│   ├── app.py             ← servidor Python
│   ├── preguntas.py       ← banco de preguntas
│   ├── index.html · style.css · game.js
│   └── README.md
└── v2/                    ← Versión 2 (juego con personaje y escenario)
    ├── app.py             ← servidor Python (sirve también las imágenes de ../img)
    ├── preguntas_v2.py    ← directorio de preguntas (normales, premio, trampa)
    ├── index.html · style.css · game.js
    └── README.md
```

## Cómo agregar preguntas

- **v1:** edita [`v1/preguntas.py`](v1/preguntas.py) (cada bloque trae instrucciones).
- **v2:** edita [`v2/preguntas_v2.py`](v2/preguntas_v2.py) — cada pregunta tiene
  `dificultad` (1-5), `tipo` (`normal` / `premio` / `trampa`), 3 opciones y la
  respuesta correcta. No hay que tocar ningún otro archivo.

---

*Proyecto académico · Metodología Cascada (Waterfall) · UTEZ.*
