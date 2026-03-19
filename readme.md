# 📚 Gestión de Biblioteca - Flask API

Este proyecto es una aplicación web dinámica desarrollada con **Flask** para la gestión de una colección de libros. Permite realizar operaciones de búsqueda, visualización detallada, registro y eliminación de ejemplares.

## 🚀 Funcionalidades

- **Listado General:** Visualización de todos los libros disponibles.
- **Búsqueda Inteligente:** Buscador dual que filtra por **Título** o **Autor** en tiempo real.
- **Vista de Detalles:** Página individual para cada libro que muestra su descripción completa.
- **Gestión de Altas:** Formulario centrado con validaciones de año y descripciones opcionales mediante `textarea`.
- **Eliminación:** Borrado de libros por título con confirmación de seguridad.
- **Interfaz Estilizada:** Diseño moderno con **CSS3 (Flexbox)** integrado en una plantilla base.

## 🛠️ Tecnologías

- **Lenguaje:** Python 3.x
- **Framework:** Flask (Estructura basada en Blueprints)
- **Motor de Plantillas:** Jinja2
- **Estilos:** HTML5 & CSS3 (Diseño responsivo)

## 📦 Instalación y Configuración

Sigue estos pasos para poner en marcha la aplicación en tu máquina local:

1. **Crear el entorno virtual:**

   ```bash
   python -m venv .venv


   ```

2. **Activar el entorno virtual**
   En Windows:

   ```bash
   .venv\Scripts\activate


   ```

   En macOS/Linux:

```bash
 source .venv/bin/activate


```

3. **Instalar dependencias**

```bash

pip install -r requirements.txt

```

4. **Ejecutar la aplicacion**

```bash
flask run

```

5. **Abrir en el navegador:**

```bash
http://127.0.0.1:5000

```
