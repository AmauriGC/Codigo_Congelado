#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Código Congelado v2 — servidor del juego.

CÓMO EJECUTARLO
---------------
1. Abre una terminal en esta carpeta (la carpeta "v2").
2. Ejecuta:   python3 app.py     (o:  python app.py)
3. Se abrirá tu navegador en  http://localhost:8000
   Si no se abre solo, copia esa dirección en el navegador.
4. Para detener el juego: presiona  Ctrl + C  en la terminal.

No necesitas instalar nada: solo la librería estándar de Python 3.

QUÉ HACE PYTHON AQUÍ
--------------------
- Guarda el DIRECTORIO de preguntas (archivo preguntas_v2.py).
- Arma una RONDA distinta en cada partida: elige un subconjunto, lo
  ordena de fácil a difícil e intercala preguntas premio / trampa
  (endpoint /api/ronda).
- Sirve la interfaz (index.html, style.css, game.js) y las imágenes
  del personaje (carpeta ../img).
- Valida si la respuesta elegida es correcta (endpoint /api/responder),
  para que la respuesta no viaje al navegador antes de tiempo.
"""

import json
import os
import random
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from preguntas_v2 import PREGUNTAS

HOST = "localhost"
PUERTO_INICIAL = 8000
DIR_BASE = os.path.dirname(os.path.abspath(__file__))
DIR_IMG = os.path.join(os.path.dirname(DIR_BASE), "img")   # ../img

# ----- Cómo se arma cada ronda -----
# Cuántas preguntas NORMALES tomar de cada nivel de dificultad (1..5).
NORMALES_POR_DIFICULTAD = {1: 2, 2: 2, 3: 2, 4: 2, 5: 1}
PREMIOS_POR_RONDA = 2     # cuántas preguntas "premio" intercalar
TRAMPAS_POR_RONDA = 1     # cuántas preguntas "trampa" intercalar

# Archivos estáticos que el navegador puede pedir (lista blanca por seguridad).
ARCHIVOS_ESTATICOS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/game.js": ("game.js", "application/javascript; charset=utf-8"),
}

# Imágenes que se sirven desde la carpeta ../img (fondo + personaje).
IMAGENES_PERMITIDAS = {
    "fondo_juego.png",
    "nez_parado_derecha.png", "nez_parado_izquierda.png",
    "nez_paso_1_derecha.png", "nez_paso_1_izquierda.png",
    "nez_paso_2_derecha.png", "nez_paso_2_izquierda.png",
    "nez_paso_3_derecha.png", "nez_paso_3_izquierda.png",
}


def _publica(p):
    """Versión de la pregunta SIN respuesta ni explicación (lo que ve el navegador)."""
    datos = {
        "id": p["id"],
        "dificultad": p["dificultad"],
        "tipo": p["tipo"],
        "tema": p["tema"],
        "pregunta": p["pregunta"],
        "codigo": p["codigo"],
        "opciones": p["opciones"],
    }
    if p["tipo"] == "premio":
        datos["premio"] = p.get("premio", "x2")
    return datos


def armar_ronda():
    """Construye una ronda nueva: elige preguntas al azar, intercala premio/trampa
    y ordena todo de la más fácil a la más difícil (con desempate aleatorio)."""
    normales = [p for p in PREGUNTAS if p["tipo"] == "normal"]
    premios = [p for p in PREGUNTAS if p["tipo"] == "premio"]
    trampas = [p for p in PREGUNTAS if p["tipo"] == "trampa"]

    elegidas = []

    # Normales: una muestra aleatoria de cada nivel de dificultad.
    for dif, cuantas in NORMALES_POR_DIFICULTAD.items():
        grupo = [p for p in normales if p["dificultad"] == dif]
        random.shuffle(grupo)
        elegidas.extend(grupo[:cuantas])

    # Premios y trampas: una muestra aleatoria del total.
    random.shuffle(premios)
    random.shuffle(trampas)
    elegidas.extend(premios[:PREMIOS_POR_RONDA])
    elegidas.extend(trampas[:TRAMPAS_POR_RONDA])

    # Orden final: de fácil a difícil; si empatan en dificultad, al azar.
    random.shuffle(elegidas)               # desempate aleatorio
    elegidas.sort(key=lambda p: p["dificultad"])

    return [_publica(p) for p in elegidas]


def buscar_pregunta(pid):
    for p in PREGUNTAS:
        if p["id"] == pid:
            return p
    return None


class ManejadorJuego(BaseHTTPRequestHandler):

    def log_message(self, *args, **kwargs):
        pass  # silenciar el log para no llenar la terminal

    # ---------- utilidades ----------
    def _responder_json(self, datos, codigo=200):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def _responder_archivo(self, ruta, tipo_contenido):
        try:
            with open(ruta, "rb") as f:
                cuerpo = f.read()
        except FileNotFoundError:
            self.send_error(404, "Archivo no encontrado")
            return
        self.send_response(200)
        self.send_header("Content-Type", tipo_contenido)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    # ---------- GET ----------
    def do_GET(self):
        if self.path in ARCHIVOS_ESTATICOS:
            nombre, tipo = ARCHIVOS_ESTATICOS[self.path]
            self._responder_archivo(os.path.join(DIR_BASE, nombre), tipo)
        elif self.path.startswith("/img/"):
            nombre = os.path.basename(self.path)
            if nombre in IMAGENES_PERMITIDAS:
                self._responder_archivo(os.path.join(DIR_IMG, nombre), "image/png")
            else:
                self.send_error(404, "Imagen no encontrada")
        elif self.path == "/api/ronda":
            ronda = armar_ronda()
            self._responder_json({"preguntas": ronda, "total": len(ronda)})
        else:
            self.send_error(404, "Ruta no encontrada")

    # ---------- POST ----------
    def do_POST(self):
        if self.path != "/api/responder":
            self.send_error(404, "Ruta no encontrada")
            return
        try:
            longitud = int(self.headers.get("Content-Length", 0))
            datos = json.loads(self.rfile.read(longitud) or b"{}")
        except (ValueError, json.JSONDecodeError):
            self._responder_json({"error": "Datos inválidos"}, 400)
            return

        pregunta = buscar_pregunta(datos.get("id"))
        if pregunta is None:
            self._responder_json({"error": "Pregunta no encontrada"}, 404)
            return

        try:
            opcion = int(datos.get("opcion"))
        except (TypeError, ValueError):
            opcion = -1

        correcta = (opcion == pregunta["respuesta"])
        self._responder_json({
            "correcto": correcta,
            "indice_correcto": pregunta["respuesta"],
            "texto_correcto": pregunta["opciones"][pregunta["respuesta"]],
            "explicacion": pregunta["explicacion"],
            "tipo": pregunta["tipo"],
            "premio": pregunta.get("premio"),
        })


def crear_servidor():
    for puerto in range(PUERTO_INICIAL, PUERTO_INICIAL + 11):
        try:
            return ThreadingHTTPServer((HOST, puerto), ManejadorJuego), puerto
        except OSError:
            continue
    raise SystemExit("No se encontró un puerto libre entre 8000 y 8010.")


def main():
    servidor, puerto = crear_servidor()
    url = f"http://{HOST}:{puerto}"
    print("=" * 54)
    print("     CÓDIGO CONGELADO  v2  -  juego de programación")
    print("=" * 54)
    print(f"  Servidor iniciado en:  {url}")
    print("  Abre esa dirección en tu navegador para jugar.")
    print("  Muévete con  A S D W  y párate 3 segundos sobre una respuesta.")
    print("  Para detener el juego:  Ctrl + C")
    print("=" * 54)
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\n  Juego detenido. ¡Hasta la próxima!")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
