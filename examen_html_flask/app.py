# Creado por Edwin Josue Sanchez Viano
# sanchez viano edwin josue

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

PREGUNTAS = [
    {
        "id": 1,
        "pregunta": "¿Qué significa HTML?",
        "opciones": [
            "HyperText Markup Language",
            "High Transfer Markup Logic",
            "Hyperlink and Text Making Language",
            "Home Tool Markup Language",
        ],
        "correcta": 0,
        "explicacion": "HTML significa HyperText Markup Language (Lenguaje de Marcado de Hipertexto).",
    },
    {
        "id": 2,
        "pregunta": "¿Cuál etiqueta define el inicio y fin de un documento HTML5?",
        "opciones": ["<body>", "<html>", "<head>", "<main>"],
        "correcta": 1,
        "explicacion": "La etiqueta <html> envuelve todo el contenido del documento HTML.",
    },
    {
        "id": 3,
        "pregunta": "¿Qué declaración debe ir en la primera línea de un archivo HTML5?",
        "opciones": ["<html5>", "<?xml version='1.0'?>", "<!DOCTYPE html>", "<meta html5>"],
        "correcta": 2,
        "explicacion": "<!DOCTYPE html> indica al navegador que el documento utiliza el estándar HTML5.",
    },
    {
        "id": 4,
        "pregunta": "¿Dónde se colocan los metadatos, el título de la pestaña y los enlaces a hojas de estilo?",
        "opciones": ["<footer>", "<head>", "<body>", "<section>"],
        "correcta": 1,
        "explicacion": "La sección <head> contiene metadatos, <title> y enlaces como <link>.",
    },
    {
        "id": 5,
        "pregunta": "¿Cuál etiqueta se utiliza para el encabezado principal más importante de una página?",
        "opciones": ["<h6>", "<header>", "<h1>", "<title>"],
        "correcta": 2,
        "explicacion": "<h1> representa el título o encabezado principal de mayor jerarquía.",
    },
    {
        "id": 6,
        "pregunta": "¿Qué etiqueta crea un párrafo de texto?",
        "opciones": ["<p>", "<br>", "<text>", "<article>"],
        "correcta": 0,
        "explicacion": "La etiqueta <p> define un párrafo.",
    },
    {
        "id": 7,
        "pregunta": "¿Cuál etiqueta crea un hipervínculo o enlace?",
        "opciones": ["<link>", "<a>", "<href>", "<url>"],
        "correcta": 1,
        "explicacion": "Los enlaces se crean con la etiqueta <a> y el atributo href.",
    },
    {
        "id": 8,
        "pregunta": "¿Qué atributo de la etiqueta <a> indica la dirección de destino del enlace?",
        "opciones": ["src", "target", "href", "rel"],
        "correcta": 2,
        "explicacion": "El atributo href especifica la URL o destino al que apunta el enlace.",
    },
    {
        "id": 9,
        "pregunta": "¿Cuál es la forma correcta de insertar una imagen en HTML?",
        "opciones": [
            "<img href='foto.png' alt='Foto'>",
            "<image src='foto.png' alt='Foto'>",
            "<img src='foto.png' alt='Foto'>",
            "<pic source='foto.png'>",
        ],
        "correcta": 2,
        "explicacion": "La etiqueta <img> usa src para la ruta de la imagen y alt para el texto alternativo.",
    },
    {
        "id": 10,
        "pregunta": "¿Qué atributo de <img> muestra un texto alternativo si la imagen no carga?",
        "opciones": ["title", "alt", "caption", "desc"],
        "correcta": 1,
        "explicacion": "El atributo alt proporciona texto alternativo accesible y de respaldo.",
    },
    {
        "id": 11,
        "pregunta": "¿Qué etiqueta crea una lista desordenada (con viñetas)?",
        "opciones": ["<ol>", "<li>", "<ul>", "<dl>"],
        "correcta": 2,
        "explicacion": "<ul> define una lista desordenada (unordered list) cuyos elementos van en <li>.",
    },
    {
        "id": 12,
        "pregunta": "¿Qué etiqueta crea una lista ordenada (numerada)?",
        "opciones": ["<ul>", "<ol>", "<list>", "<order>"],
        "correcta": 1,
        "explicacion": "<ol> define una lista ordenada (ordered list).",
    },
    {
        "id": 13,
        "pregunta": "¿Qué etiqueta define cada elemento dentro de una lista <ul> o <ol>?",
        "opciones": ["<item>", "<li>", "<tr>", "<td>"],
        "correcta": 1,
        "explicacion": "<li> (list item) representa cada elemento de una lista.",
    },
    {
        "id": 14,
        "pregunta": "¿Qué etiqueta inserta un salto de línea simple?",
        "opciones": ["<hr>", "<br>", "<lb>", "<newline>"],
        "correcta": 1,
        "explicacion": "<br> inserta un salto de línea sin crear un nuevo párrafo.",
    },
    {
        "id": 15,
        "pregunta": "¿Cuál es la sintaxis correcta de un comentario en HTML?",
        "opciones": [
            "// comentario",
            "/* comentario */",
            "<!-- comentario -->",
            "# comentario",
        ],
        "correcta": 2,
        "explicacion": "Los comentarios en HTML se escriben entre <!-- y -->.",
    },
    {
        "id": 16,
        "pregunta": "¿Qué etiqueta agrupa las celdas de encabezado en una tabla HTML?",
        "opciones": ["<tr>", "<td>", "<th>", "<thead>"],
        "correcta": 2,
        "explicacion": "<th> define una celda de encabezado (table header) dentro de una fila <tr>.",
    },
    {
        "id": 17,
        "pregunta": "¿Qué etiqueta se utiliza para crear un formulario en HTML?",
        "opciones": ["<input>", "<form>", "<fieldset>", "<label>"],
        "correcta": 1,
        "explicacion": "<form> envuelve los controles de entrada para enviar datos.",
    },
    {
        "id": 18,
        "pregunta": "¿Qué atributo de <input> permite que el usuario escriba su correo electrónico con validación básica de formato?",
        "opciones": ["type='mail'", "type='email'", "type='text-email'", "mode='email'"],
        "correcta": 1,
        "explicacion": "El atributo type='email' indica un campo de entrada de correo electrónico.",
    },
    {
        "id": 19,
        "pregunta": "¿Cuál etiqueta semántica representa el contenido principal único del documento?",
        "opciones": ["<main>", "<aside>", "<nav>", "<meta>"],
        "correcta": 0,
        "explicacion": "<main> delimita el contenido principal y central de la página.",
    },
    {
        "id": 20,
        "pregunta": "¿Qué etiqueta asocia una etiqueta de texto descriptiva con un control de formulario?",
        "opciones": ["<caption>", "<label>", "<legend>", "<mark>"],
        "correcta": 1,
        "explicacion": "La etiqueta <label> mejora la accesibilidad y permite enfocar el campo al hacer clic en el texto.",
    },
]

PUNTOS_POR_PREGUNTA = 0.5


@app.route("/")
def index():
    return render_template(
        "index.html",
        preguntas=PREGUNTAS,
        total_preguntas=len(PREGUNTAS),
        puntos_por_pregunta=PUNTOS_POR_PREGUNTA,
    )


@app.post("/api/calificar")
def calificar():
    datos = request.get_json(silent=True) or {}
    respuestas = datos.get("respuestas", {})

    aciertos = 0
    detalle = []

    for q in PREGUNTAS:
        qid_str = str(q["id"])
        seleccion = respuestas.get(qid_str, respuestas.get(q["id"]))
        es_correcta = seleccion == q["correcta"]
        if es_correcta:
            aciertos += 1

        detalle.append(
            {
                "id": q["id"],
                "seleccion": seleccion,
                "correcta": q["correcta"],
                "es_correcta": es_correcta,
                "puntos": PUNTOS_POR_PREGUNTA if es_correcta else 0.0,
                "explicacion": q["explicacion"],
            }
        )

    calificacion = round(aciertos * PUNTOS_POR_PREGUNTA, 2)
    if calificacion.is_integer():
        calificacion = int(calificacion)

    return jsonify(
        {
            "aciertos": aciertos,
            "total": len(PREGUNTAS),
            "puntos_por_pregunta": PUNTOS_POR_PREGUNTA,
            "calificacion": calificacion,
            "calificacion_maxima": 10,
            "detalle": detalle,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
