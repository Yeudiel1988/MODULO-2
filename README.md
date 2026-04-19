# Módulo 2 - Biblioteca personal con Python y SQLite

## Descripción del proyecto
Este proyecto consiste en una aplicación de línea de comandos desarrollada en Python para administrar una biblioteca personal. La información se almacena en una base de datos SQLite, permitiendo registrar y gestionar libros con sus datos principales.

La aplicación permite:
- Agregar libros
- Actualizar información de libros
- Eliminar libros
- Ver el listado completo
- Buscar libros por título, autor o género
- Salir del programa correctamente

## Tecnologías utilizadas
- Python 3
- SQLite
- Biblioteca estándar `sqlite3`

## Estructura del proyecto
- `app.py`: aplicación principal con el menú interactivo
- `schema.sql`: estructura de la base de datos
- `README.md`: documentación del proyecto
- `.gitignore`: archivos que Git debe ignorar
- `entrega_plataforma.txt`: texto listo para pegar en la plataforma
- `pasos_para_subir_a_github.md`: guía rápida para GitHub

## Instrucciones de ejecución
1. Tener Python 3 instalado.
2. Descargar o clonar este repositorio.
3. Abrir una terminal en la carpeta del proyecto.
4. Ejecutar el programa con:

```bash
python app.py
```

Al ejecutarlo por primera vez, el sistema creará automáticamente el archivo `biblioteca.db` con la tabla `libros`.

## Base de datos
La base de datos contiene la tabla `libros` con los siguientes campos:
- `id`
- `titulo`
- `autor`
- `genero`
- `estado_lectura`

## Nota
La captura del programa en uso es opcional, según las indicaciones de la asignación.
