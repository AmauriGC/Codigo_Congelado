# -*- coding: utf-8 -*-
"""
Código Congelado v2 — DIRECTORIO DE PREGUNTAS.

Aquí viven TODAS las preguntas del juego. En cada partida el servidor
arma una ronda distinta: elige un subconjunto, lo ordena de las más
fáciles a las más difíciles e intercala preguntas PREMIO y TRAMPA.
Por eso nunca se juega exactamente la misma ronda dos veces.

----------------------------------------------------------------------
CAMPOS DE CADA PREGUNTA
----------------------------------------------------------------------
    "id"          -> número único (no se repite).
    "dificultad"  -> 1 (muy fácil) ... 5 (muy difícil).  Sirve para ordenar.
    "tipo"        -> "normal"  : pregunta común.
                     "premio"  : si la aciertas te llevas un bonus.
                     "trampa"  : pregunta con "gancho"; si fallas duele el doble.
    "tema"        -> "variables", "condicionales", "ciclos" o "funciones".
    "pregunta"    -> el enunciado.
    "codigo"      -> fragmento de código a mostrar (usa \n para varias líneas).
    "opciones"    -> LISTA de exactamente 3 textos (una por plataforma).
    "respuesta"   -> índice de la opción correcta: 0, 1 o 2.
    "explicacion" -> por qué esa es la respuesta.
    "premio"      -> SOLO en tipo "premio". Puede ser:
                     "x2"      -> el próximo acierto vale el doble.
                     "vida"    -> +1 vida.
                     "revivir" -> +1 ficha para revivir gratis al quedarte sin vidas.

----------------------------------------------------------------------
CÓMO AGREGAR UNA PREGUNTA
----------------------------------------------------------------------
Copia un bloque, ponle un "id" nuevo y cambia los valores. No hay que
tocar ningún otro archivo: el juego la incluirá sola en futuras rondas.
----------------------------------------------------------------------
"""

PREGUNTAS = [

    # ================================================================
    # DIFICULTAD 1 — MUY FÁCIL (variables, lo más básico)
    # ================================================================
    {
        "id": 1, "dificultad": 1, "tipo": "normal", "tema": "variables",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "let x = 5;\nlet y = 3;\nconsole.log(x + y);",
        "opciones": ["8", "53", "Error"],
        "respuesta": 0,
        "explicacion": "x vale 5 y y vale 3. El operador + suma los números: 5 + 3 = 8.",
    },
    {
        "id": 2, "dificultad": 1, "tipo": "normal", "tema": "variables",
        "pregunta": "¿Qué valor se imprime?",
        "codigo": "let edad = 10;\nedad = edad + 1;\nconsole.log(edad);",
        "opciones": ["10", "11", "edad + 1"],
        "respuesta": 1,
        "explicacion": "Primero edad vale 10; luego le sumamos 1 y guardamos el resultado: edad pasa a valer 11.",
    },
    {
        "id": 3, "dificultad": 1, "tipo": "normal", "tema": "variables",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let nombre = "Ana";\nconsole.log(nombre);',
        "opciones": ["nombre", "Ana", "\"Ana\""],
        "respuesta": 1,
        "explicacion": "console.log muestra el VALOR de la variable, que es el texto Ana (sin las comillas).",
    },
    {
        "id": 4, "dificultad": 1, "tipo": "normal", "tema": "variables",
        "pregunta": "¿Qué valor tiene 'total' al final?",
        "codigo": "let a = 4;\nlet b = 2;\nlet total = a * b;\nconsole.log(total);",
        "opciones": ["42", "6", "8"],
        "respuesta": 2,
        "explicacion": "total = a * b = 4 * 2 = 8.",
    },
    {
        "id": 5, "dificultad": 1, "tipo": "normal", "tema": "variables",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "let precio = 100;\nlet descuento = 20;\nconsole.log(precio - descuento);",
        "opciones": ["80", "120", "100"],
        "respuesta": 0,
        "explicacion": "100 - 20 = 80.",
    },

    # ================================================================
    # DIFICULTAD 2 — FÁCIL (concatenación, condicionales simples)
    # ================================================================
    {
        "id": 6, "dificultad": 2, "tipo": "normal", "tema": "variables",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let nombre = "Ana";\nlet edad = 20;\nconsole.log(nombre + edad);',
        "opciones": ["Ana 20", "Ana20", "20"],
        "respuesta": 1,
        "explicacion": 'Con + entre texto y número, JavaScript convierte el número a texto y los pega: "Ana" + 20 -> "Ana20".',
    },
    {
        "id": 7, "dificultad": 2, "tipo": "normal", "tema": "condicionales",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let edad = 16;\nif (edad >= 18) {\n  console.log("Mayor");\n} else {\n  console.log("Menor");\n}',
        "opciones": ["Mayor", "Menor", "16"],
        "respuesta": 1,
        "explicacion": "edad vale 16. La condición edad >= 18 es falsa, así que se ejecuta el else: imprime Menor.",
    },
    {
        "id": 8, "dificultad": 2, "tipo": "normal", "tema": "condicionales",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let lluvia = true;\nif (lluvia) {\n  console.log("Lleva paraguas");\n} else {\n  console.log("Sal sin paraguas");\n}',
        "opciones": ["Lleva paraguas", "Sal sin paraguas", "true"],
        "respuesta": 0,
        "explicacion": "lluvia es true, así que se ejecuta el bloque del if: imprime \"Lleva paraguas\".",
    },
    {
        "id": 9, "dificultad": 2, "tipo": "normal", "tema": "variables",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let a = "3";\nlet b = 4;\nconsole.log(a + b);',
        "opciones": ["7", "34", "Error"],
        "respuesta": 1,
        "explicacion": 'a es el TEXTO "3" (tiene comillas), no el número 3. "3" + 4 concatena: "34".',
    },
    {
        "id": 10, "dificultad": 2, "tipo": "normal", "tema": "condicionales",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let nota = 8;\nif (nota >= 6) {\n  console.log("Aprobado");\n}\nconsole.log("Fin");',
        "opciones": ["Aprobado", "Aprobado\\nFin", "Fin"],
        "respuesta": 1,
        "explicacion": "La condición se cumple (8 >= 6), así que imprime \"Aprobado\". Luego, fuera del if, imprime \"Fin\".",
    },

    # ================================================================
    # DIFICULTAD 3 — MEDIO (ciclos)
    # ================================================================
    {
        "id": 11, "dificultad": 3, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Qué números imprime este ciclo (uno por línea)?",
        "codigo": "for (let i = 0; i < 3; i++) {\n  console.log(i);\n}",
        "opciones": ["0 1 2 3", "0 1 2", "1 2 3"],
        "respuesta": 1,
        "explicacion": "Empieza en i = 0 y se repite mientras i < 3: muestra 0, 1 y 2. Con i = 3 ya no entra.",
    },
    {
        "id": 12, "dificultad": 3, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Qué valor tiene 'suma' al final?",
        "codigo": "let suma = 0;\nfor (let i = 1; i <= 4; i++) {\n  suma = suma + i;\n}\nconsole.log(suma);",
        "opciones": ["10", "24", "7"],
        "respuesta": 0,
        "explicacion": "Va sumando 1 + 2 + 3 + 4 = 10.",
    },
    {
        "id": 13, "dificultad": 3, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "let i = 0;\nwhile (i < 3) {\n  i++;\n}\nconsole.log(i);",
        "opciones": ["0", "2", "3"],
        "respuesta": 2,
        "explicacion": "El while suma 1 mientras i < 3: i pasa por 1, 2 y 3. Con i = 3 ya no entra, así que imprime 3.",
    },
    {
        "id": 14, "dificultad": 3, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Cuántas veces se imprime \"hola\"?",
        "codigo": 'for (let i = 5; i > 0; i--) {\n  console.log("hola");\n}',
        "opciones": ["4 veces", "5 veces", "infinitas veces"],
        "respuesta": 1,
        "explicacion": "i empieza en 5 y baja: 5, 4, 3, 2, 1 -> 5 vueltas. Con i = 0 la condición i > 0 es falsa.",
    },
    {
        "id": 15, "dificultad": 3, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "let p = 1;\nfor (let i = 1; i <= 3; i++) {\n  p = p * i;\n}\nconsole.log(p);",
        "opciones": ["6", "7", "9"],
        "respuesta": 0,
        "explicacion": "p arranca en 1 y se multiplica: 1*1=1, 1*2=2, 2*3=6.",
    },

    # ================================================================
    # DIFICULTAD 4 — DIFÍCIL (funciones, ciclos con detalle)
    # ================================================================
    {
        "id": 16, "dificultad": 4, "tipo": "normal", "tema": "funciones",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "function suma(a, b) {\n  return a + b;\n}\nconsole.log(suma(4, 6));",
        "opciones": ["46", "10", "undefined"],
        "respuesta": 1,
        "explicacion": "La función recibe a = 4 y b = 6 y devuelve a + b = 10.",
    },
    {
        "id": 17, "dificultad": 4, "tipo": "normal", "tema": "funciones",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'function saludar(nombre) {\n  return "Hola, " + nombre;\n}\nconsole.log(saludar("Luis"));',
        "opciones": ["Hola, nombre", "Hola, Luis", "Error"],
        "respuesta": 1,
        "explicacion": 'nombre toma el valor "Luis", así que devuelve "Hola, " + "Luis" = "Hola, Luis".',
    },
    {
        "id": 18, "dificultad": 4, "tipo": "normal", "tema": "funciones",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "function doble(n) {\n  return n * 2;\n}\nconsole.log(doble(doble(3)));",
        "opciones": ["6", "12", "9"],
        "respuesta": 1,
        "explicacion": "doble(3) = 6; luego doble(6) = 12.",
    },
    {
        "id": 19, "dificultad": 4, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Qué valor tiene 'cont' al final?",
        "codigo": "let cont = 0;\nfor (let i = 1; i <= 6; i++) {\n  if (i % 2 === 0) {\n    cont++;\n  }\n}\nconsole.log(cont);",
        "opciones": ["3", "6", "2"],
        "respuesta": 0,
        "explicacion": "cont sube solo con los pares entre 1 y 6: 2, 4 y 6 -> son 3.",
    },
    {
        "id": 20, "dificultad": 4, "tipo": "normal", "tema": "funciones",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "function f(x) {\n  if (x > 0) {\n    return \"positivo\";\n  }\n  return \"no positivo\";\n}\nconsole.log(f(-3));",
        "opciones": ["positivo", "no positivo", "undefined"],
        "respuesta": 1,
        "explicacion": "x vale -3; la condición x > 0 es falsa, así que llega al segundo return: \"no positivo\".",
    },

    # ================================================================
    # DIFICULTAD 5 — MUY DIFÍCIL (combinaciones)
    # ================================================================
    {
        "id": 21, "dificultad": 5, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Cuántas veces se imprime \"x\" en total?",
        "codigo": 'for (let i = 0; i < 2; i++) {\n  for (let j = 0; j < 3; j++) {\n    console.log("x");\n  }\n}',
        "opciones": ["5 veces", "6 veces", "3 veces"],
        "respuesta": 1,
        "explicacion": "Por cada vuelta del ciclo de afuera (2) se hacen 3 vueltas del de adentro: 2 * 3 = 6.",
    },
    {
        "id": 22, "dificultad": 5, "tipo": "normal", "tema": "funciones",
        "pregunta": "¿Qué imprime este código?",
        "codigo": "function acumular(lista) {\n  let s = 0;\n  for (let n of lista) {\n    s += n;\n  }\n  return s;\n}\nconsole.log(acumular([2, 5, 3]));",
        "opciones": ["10", "253", "[2,5,3]"],
        "respuesta": 0,
        "explicacion": "Recorre la lista sumando: 2 + 5 + 3 = 10.",
    },
    {
        "id": 23, "dificultad": 5, "tipo": "normal", "tema": "condicionales",
        "pregunta": "¿Qué imprime este código?",
        "codigo": 'let x = 5;\nif (x > 0 && x < 10) {\n  console.log("en rango");\n} else {\n  console.log("fuera");\n}',
        "opciones": ["en rango", "fuera", "Error"],
        "respuesta": 0,
        "explicacion": "x es 5: cumple x > 0 Y también x < 10. Con && ambas deben ser ciertas, y lo son.",
    },
    {
        "id": 24, "dificultad": 5, "tipo": "normal", "tema": "ciclos",
        "pregunta": "¿Qué imprime al final?",
        "codigo": 'let texto = "";\nfor (let i = 1; i <= 3; i++) {\n  texto = texto + i;\n}\nconsole.log(texto);',
        "opciones": ["6", "123", "1 2 3"],
        "respuesta": 1,
        "explicacion": 'texto empieza vacío y va PEGANDO cada número como texto: "" + 1 -> "1", "1" + 2 -> "12", "12" + 3 -> "123".',
    },

    # ================================================================
    # PREGUNTAS PREMIO  (si las aciertas, te llevas un bonus)
    # ================================================================
    {
        "id": 50, "dificultad": 2, "tipo": "premio", "premio": "x2", "tema": "variables",
        "pregunta": "PREMIO ×2 — si aciertas, tu próximo acierto vale el DOBLE.",
        "codigo": "let a = 7;\nlet b = a;\na = 100;\nconsole.log(b);",
        "opciones": ["7", "100", "a"],
        "respuesta": 0,
        "explicacion": "Al hacer b = a se copió el VALOR (7). Cambiar 'a' después no afecta a 'b': b sigue valiendo 7.",
    },
    {
        "id": 51, "dificultad": 3, "tipo": "premio", "premio": "vida", "tema": "condicionales",
        "pregunta": "PREMIO ❤️ — si aciertas, ganas +1 vida.",
        "codigo": 'let n = 9;\nif (n % 3 === 0) {\n  console.log("múltiplo de 3");\n} else {\n  console.log("no lo es");\n}',
        "opciones": ["múltiplo de 3", "no lo es", "0"],
        "respuesta": 0,
        "explicacion": "9 entre 3 da residuo 0, así que n % 3 === 0 es verdadero: imprime \"múltiplo de 3\".",
    },
    {
        "id": 52, "dificultad": 3, "tipo": "premio", "premio": "revivir", "tema": "ciclos",
        "pregunta": "PREMIO ⭐ — si aciertas, ganas 1 ficha para REVIVIR gratis.",
        "codigo": "let r = 0;\nfor (let i = 0; i < 10; i += 2) {\n  r++;\n}\nconsole.log(r);",
        "opciones": ["5", "10", "4"],
        "respuesta": 0,
        "explicacion": "i va de 2 en 2: 0, 2, 4, 6, 8 -> 5 vueltas, así que r vale 5.",
    },
    {
        "id": 53, "dificultad": 4, "tipo": "premio", "premio": "x2", "tema": "funciones",
        "pregunta": "PREMIO ×2 — si aciertas, tu próximo acierto vale el DOBLE.",
        "codigo": "function mayor(a, b) {\n  if (a > b) return a;\n  return b;\n}\nconsole.log(mayor(3, 8));",
        "opciones": ["3", "8", "true"],
        "respuesta": 1,
        "explicacion": "3 > 8 es falso, así que no entra al primer return; llega al segundo y devuelve b = 8.",
    },
    {
        "id": 54, "dificultad": 5, "tipo": "premio", "premio": "vida", "tema": "ciclos",
        "pregunta": "PREMIO ❤️ — si aciertas, ganas +1 vida.",
        "codigo": "let s = 0;\nfor (let i = 1; i <= 5; i++) {\n  if (i === 3) continue;\n  s += i;\n}\nconsole.log(s);",
        "opciones": ["15", "12", "10"],
        "respuesta": 1,
        "explicacion": "Suma 1 + 2 + 4 + 5 = 12. El 'continue' salta la vuelta cuando i vale 3, así que el 3 no se suma.",
    },

    # ================================================================
    # PREGUNTAS TRAMPA  (tienen "gancho": si fallas, pierdes 2 vidas)
    # ================================================================
    {
        "id": 70, "dificultad": 2, "tipo": "trampa", "tema": "variables",
        "pregunta": "TRAMPA ⚠️ — ¡cuidado! Si fallas pierdes 2 vidas. ¿Qué imprime?",
        "codigo": 'console.log("5" + 1);',
        "opciones": ["6", "51", "Error"],
        "respuesta": 1,
        "explicacion": '"5" está entre comillas: es TEXTO, no número. Texto + número se concatena -> "51". (Si fuera 5 + 1 daría 6.)',
    },
    {
        "id": 71, "dificultad": 3, "tipo": "trampa", "tema": "variables",
        "pregunta": "TRAMPA ⚠️ — ¡cuidado! Si fallas pierdes 2 vidas. ¿Qué imprime?",
        "codigo": 'console.log("10" - 3);',
        "opciones": ["7", "103", "Error"],
        "respuesta": 0,
        "explicacion": 'Aquí pasa lo contrario que con +: el operador - obliga a convertir "10" a número, así que "10" - 3 = 7.',
    },
    {
        "id": 72, "dificultad": 4, "tipo": "trampa", "tema": "condicionales",
        "pregunta": "TRAMPA ⚠️ — ¡cuidado! Si fallas pierdes 2 vidas. ¿Qué imprime?",
        "codigo": 'let x = 2;\nif (x = 5) {\n  console.log("entró");\n} else {\n  console.log("no entró");\n}',
        "opciones": ["no entró", "entró", "Error"],
        "respuesta": 1,
        "explicacion": "Hay un solo '=' : eso ASIGNA, no compara. x pasa a valer 5 y como 5 es 'verdadero', el if entra e imprime \"entró\".",
    },
    {
        "id": 73, "dificultad": 5, "tipo": "trampa", "tema": "ciclos",
        "pregunta": "TRAMPA ⚠️ — ¡cuidado! Si fallas pierdes 2 vidas. ¿Cuántas veces imprime?",
        "codigo": 'for (let i = 0; i < 3; i--) {\n  console.log("uy");\n}',
        "opciones": ["3 veces", "ninguna (0 veces)", "infinitas veces (bucle infinito)"],
        "respuesta": 2,
        "explicacion": "i empieza en 0 y en cada vuelta hace i-- (resta 1), así que i = -1, -2, -3... siempre es < 3: nunca termina.",
    },
]
