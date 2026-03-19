from flask import Blueprint, render_template,redirect,url_for,request

# Creamos el blueprint
main_bp = Blueprint('main', __name__)
libros = [
    {
        "titulo": "Ficciones", 
        "autor": "Jorge Luis Borges", 
        "anio": 1944, 
        "descripcion": "Una colección de cuentos clásicos de la literatura universal."
    },
    {
        "titulo": "Rayuela", 
        "autor": "Julio Cortázar", 
        "anio": 1963, 
        "descripcion": "Una novela que permite múltiples formas de lectura."
    },
    {
        "titulo": "El Aleph", 
        "autor": "Jorge Luis Borges", 
        "anio": 1949, 
        "descripcion": ""  # Sin descripción
    },
    {
        "titulo": "Sobre héroes y tumbas", 
        "autor": "Ernesto Sabato", 
        "anio": 1961, 
        "descripcion": ""  # Sin descripción
    }
]

@main_bp.route("/")
def index():
    return render_template("index.html",lista=libros)

@main_bp.route("/eliminar/<titulo>")
def eliminar(titulo):
    global libros
    
    for libro in libros:
        if libro['titulo'].strip() == titulo.strip():
            libros.remove(libro)
            break  
            
    return redirect(url_for('main.index'))


@main_bp.route("/buscar")
def buscar():
    termino = request.args.get('autor', '').lower() # 'termino' es más genérico
    resultados = []

    for libro in libros:
        # Buscamos COINCIDENCIA en título O en autor
        if termino in libro['autor'].lower() or termino in libro['titulo'].lower():
            resultados.append(libro)

    return render_template("index.html", lista=resultados, busqueda=termino)


@main_bp.route("/agregar", methods=['GET', 'POST'])
def agregar():
    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        autor = request.form.get('autor', '').strip()
        dato_anio = request.form.get('anio', '0')
        descripcion = request.form.get('descripcion', '').strip()

        try:
            anio_final = int(dato_anio)
        except ValueError:
            anio_final = 0

        if titulo and autor:
            nuevo_libro = {
                "titulo": titulo,
                "autor": autor,
                "anio": anio_final,
                "descripcion": descripcion  # Se guarda lo que escribió o ""
            }
            libros.append(nuevo_libro)
            return redirect(url_for('main.index'))

    return render_template("agregar_libro.html")

@main_bp.route("/detalles/<titulo>")
def detalles(titulo):
    # Buscamos el libro que coincida con el título
    libro_encontrado = None
    for libro in libros:
        if libro['titulo'].lower() == titulo.lower().strip():
            libro_encontrado = libro
            break
    
    # Si lo encontramos, mostramos la plantilla de detalles
    if libro_encontrado:
        return render_template("detalles.html", libro=libro_encontrado)
    
    # Si no existe (por si alguien escribe mal la URL), vuelve al inicio
    return redirect(url_for('main.index'))

@main_bp.app_errorhandler(404)
def handle_error_404(e):
    return redirect(url_for("main.index"))