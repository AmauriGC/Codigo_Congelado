# -*- coding: utf-8 -*-
"""
Banco de preguntas del juego "Código Congelado".

Temas cubiertos: variables, condicionales, ciclos y funciones.

----------------------------------------------------------------------
CÓMO AGREGAR UNA PREGUNTA NUEVA (o un nivel nuevo)
----------------------------------------------------------------------
Copia y pega un bloque de la lista PREGUNTAS y cambia los valores:

    "id"        -> número único (no se puede repetir).
    "nivel"     -> orden en que aparece la pregunta (1, 2, 3, ...).
    "tema"      -> "variables", "condicionales", "ciclos" o "funciones".
    "pregunta"  -> el enunciado que verá el jugador.
    "codigo"    -> el fragmento de código a mostrar (puede tener varias líneas
                   usando \n; aquí se escribe con triple comilla para que sea cómodo).
    "opciones"  -> diccionario con las cuatro opciones: "A", "B", "C", "D".
    "respuesta" -> la letra correcta: "A", "B", "C" o "D".
    "explicacion" -> texto corto que explica por qué esa es la respuesta.

No hace falta tocar nada más: el juego carga automáticamente todas las
preguntas de esta lista, ordenadas por "nivel".
----------------------------------------------------------------------
"""

PREGUNTAS = [
    # ---------------- VARIABLES ----------------
    {
        "id": 1,
        "nivel": 1,
        "tema": "variables",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "let x = 5;\nlet y = 3;\nconsole.log(x + y);",
        "opciones": {
            "A": "8",
            "B": "53",
            "C": "x + y",
            "D": "Error",
        },
        "respuesta": "A",
        "explicacion": "x vale 5 y y vale 3. El operador + suma los dos números: 5 + 3 = 8.",
    },
    {
        "id": 2,
        "nivel": 2,
        "tema": "variables",
        "pregunta": "¿Qué valor se imprime?",
        "codigo": "let precio = 100;\nlet descuento = 20;\nlet total = precio - descuento;\nconsole.log(total);",
        "opciones": {
            "A": "120",
            "B": "precio - descuento",
            "C": "80",
            "D": "100",
        },
        "respuesta": "C",
        "explicacion": "total = precio - descuento = 100 - 20 = 80, y eso es lo que muestra console.log.",
    },
    {
        "id": 3,
        "nivel": 3,
        "tema": "variables",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let nombre = "Ana";\nlet edad = 20;\nconsole.log(nombre + edad);',
        "opciones": {
            "A": "Ana 20",
            "B": "Ana20",
            "C": "20",
            "D": "Error",
        },
        "respuesta": "B",
        "explicacion": 'Cuando se usa + entre un texto y un número, JavaScript convierte el número en texto y los une (concatenación): "Ana" + 20 -> "Ana20".',
    },
    # ---------------- CONDICIONALES ----------------
    {
        "id": 4,
        "nivel": 4,
        "tema": "condicionales",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let edad = 16;\nif (edad >= 18) {\n  console.log("Mayor de edad");\n} else {\n  console.log("Menor de edad");\n}',
        "opciones": {
            "A": "Mayor de edad",
            "B": "16",
            "C": "true",
            "D": "Menor de edad",
        },
        "respuesta": "D",
        "explicacion": 'edad vale 16. La condición edad >= 18 es falsa, así que se ejecuta el bloque else y se imprime "Menor de edad".',
    },
    {
        "id": 5,
        "nivel": 5,
        "tema": "condicionales",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let n = 7;\nif (n % 2 === 0) {\n  console.log("Par");\n} else {\n  console.log("Impar");\n}',
        "opciones": {
            "A": "Impar",
            "B": "Par",
            "C": "1",
            "D": "7",
        },
        "respuesta": "A",
        "explicacion": '7 % 2 da 1 (el residuo de dividir 7 entre 2). Como 1 no es igual a 0, la condición es falsa y se imprime "Impar".',
    },
    # ---------------- CICLOS ----------------
    {
        "id": 6,
        "nivel": 6,
        "tema": "ciclos",
        "pregunta": "¿Qué números imprime este ciclo (uno por línea)?",
        "codigo": "for (let i = 0; i < 3; i++) {\n  console.log(i);\n}",
        "opciones": {
            "A": "0 1 2 3",
            "B": "1 2 3",
            "C": "0 1 2",
            "D": "3",
        },
        "respuesta": "C",
        "explicacion": "El ciclo empieza en i = 0 y se repite mientras i < 3, mostrando 0, 1 y 2. Cuando i llega a 3 ya no entra.",
    },
    {
        "id": 7,
        "nivel": 7,
        "tema": "ciclos",
        "pregunta": "¿Qué valor tiene 'suma' al final?",
        "codigo": "let suma = 0;\nfor (let i = 1; i <= 4; i++) {\n  suma = suma + i;\n}\nconsole.log(suma);",
        "opciones": {
            "A": "24",
            "B": "10",
            "C": "7",
            "D": "4",
        },
        "respuesta": "B",
        "explicacion": "El ciclo va sumando 1 + 2 + 3 + 4 dentro de la variable suma: el resultado es 10.",
    },
    {
        "id": 8,
        "nivel": 8,
        "tema": "ciclos",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "let i = 0;\nwhile (i < 3) {\n  i++;\n}\nconsole.log(i);",
        "opciones": {
            "A": "0",
            "B": "2",
            "C": "bucle infinito",
            "D": "3",
        },
        "respuesta": "D",
        "explicacion": "i empieza en 0 y el ciclo while le suma 1 mientras i < 3: queda en 1, 2 y luego 3. Con i = 3 ya no entra, así que imprime 3.",
    },
    # ---------------- FUNCIONES ----------------
    {
        "id": 9,
        "nivel": 9,
        "tema": "funciones",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "function suma(a, b) {\n  return a + b;\n}\nconsole.log(suma(4, 6));",
        "opciones": {
            "A": "10",
            "B": "46",
            "C": "a + b",
            "D": "undefined",
        },
        "respuesta": "A",
        "explicacion": "La función suma recibe a = 4 y b = 6 y devuelve a + b = 10.",
    },
    {
        "id": 10,
        "nivel": 10,
        "tema": "funciones",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'function saludar(nombre) {\n  return "Hola, " + nombre;\n}\nconsole.log(saludar("Luis"));',
        "opciones": {
            "A": "Hola, nombre",
            "B": "Hola,",
            "C": "Hola, Luis",
            "D": "Error",
        },
        "respuesta": "C",
        "explicacion": 'La función recibe nombre = "Luis" y devuelve "Hola, " + "Luis" = "Hola, Luis".',
    },
]
