#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Código Congelado — servidor del juego.

CÓMO EJECUTARLO
---------------
1. Abre una terminal en esta carpeta.
2. Ejecuta:   python3 app.py     (o:  python app.py)
3. Se abrirá tu navegador en  http://localhost:8000
   (si no se abre solo, copia esa dirección en el navegador).
4. Para detener el juego: presiona  Ctrl + C  en la terminal.

No necesitas instalar nada: solo usa la librería estándar de Python 3.

QUÉ HACE PYTHON AQUÍ
--------------------
- Guarda el banco de preguntas (archivo preguntas.py).
- Sirve la interfaz del juego (index.html, style.css, game.js).
- Valida en el servidor si la respuesta elegida es correcta
  (endpoint /api/responder), para que la respuesta correcta no
  viaje al navegador antes de tiempo.
"""

import json
import os
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from preguntas import PREGUNTAS

HOST = "localhost"
PUERTO_INICIAL = 8000
DIR_BASE = os.path.dirname(os.path.abspath(__file__))

# Lista blanca de archivos que el navegador puede pedir (por seguridad).
ARCHIVOS_ESTATICOS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/game.js": ("game.js", "application/javascript; charset=utf-8"),
}


def preguntas_para_el_navegador():
    """Devuelve las preguntas SIN la respuesta correcta ni la explicación,
    ordenadas por nivel. Eso es lo único que se manda al navegador al inicio."""
    ordenadas = sorted(PREGUNTAS, key=lambda p: p["nivel"])
    return [
        {
            "id": p["id"],
            "nivel": p["nivel"],
            "tema": p["tema"],
            "pregunta": p["pregunta"],
            "codigo": p["codigo"],
            "opciones": p["opciones"],
        }
        for p in ordenadas
    ]


def buscar_pregunta(pid):
    for p in PREGUNTAS:
        if p["id"] == pid:
            return p
    return None


class ManejadorJuego(BaseHTTPRequestHandler):

    # Evita que el servidor llene la terminal con líneas de log en cada petición.
    def log_message(self, *args, **kwargs):
        pass

    # ---------- utilidades para responder ----------
    def _responder_json(self, datos, codigo=200):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def _responder_archivo(self, nombre_archivo, tipo_contenido):
        ruta = os.path.join(DIR_BASE, nombre_archivo)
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

    # ---------- peticiones GET ----------
    def do_GET(self):
        if self.path in ARCHIVOS_ESTATICOS:
            nombre, tipo = ARCHIVOS_ESTATICOS[self.path]
            self._responder_archivo(nombre, tipo)
        elif self.path == "/api/preguntas":
            preguntas = preguntas_para_el_navegador()
            self._responder_json({"preguntas": preguntas, "total": len(preguntas)})
        else:
            self.send_error(404, "Ruta no encontrada")

    # ---------- peticiones POST ----------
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

        pid = datos.get("id")
        opcion = datos.get("opcion")
        pregunta = buscar_pregunta(pid)
        if pregunta is None:
            self._responder_json({"error": "Pregunta no encontrada"}, 404)
            return

        es_correcta = (opcion == pregunta["respuesta"])
        self._responder_json({
            "correcto": es_correcta,
            "respuesta_correcta": pregunta["respuesta"],
            "texto_correcto": pregunta["opciones"][pregunta["respuesta"]],
            "explicacion": pregunta["explicacion"],
        })


def crear_servidor():
    """Intenta abrir el servidor en el puerto 8000; si está ocupado, prueba los siguientes."""
    for puerto in range(PUERTO_INICIAL, PUERTO_INICIAL + 11):
        try:
            servidor = ThreadingHTTPServer((HOST, puerto), ManejadorJuego)
            return servidor, puerto
        except OSError:
            continue
    raise SystemExit("No se encontró un puerto libre entre 8000 y 8010. Cierra otros programas e inténtalo de nuevo.")


def main():
    servidor, puerto = crear_servidor()
    url = f"http://{HOST}:{puerto}"
    print("=" * 52)
    print("        CÓDIGO CONGELADO  -  juego de programación")
    print("=" * 52)
    print(f"  Servidor iniciado en:  {url}")
    print("  Abre esa dirección en tu navegador para jugar.")
    print("  Para detener el juego:  Ctrl + C")
    print("=" * 52)
    try:
        webbrowser.open(url)
    except Exception:
        pass  # si no se puede abrir el navegador, no pasa nada: se abre a mano.
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\n  Juego detenido. ¡Hasta la próxima!")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
