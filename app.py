import sqlite3
from pathlib import Path

DB_NAME = "biblioteca.db"


def conectar_db():
    """Crea la conexión a la base de datos SQLite."""
    return sqlite3.connect(DB_NAME)


def crear_tabla():
    """Crea la tabla de libros si no existe."""
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                genero TEXT NOT NULL,
                estado_lectura TEXT NOT NULL CHECK (estado_lectura IN ('leido', 'no leido'))
            )
            """
        )
        conn.commit()


def limpiar_texto(texto):
    """Limpia espacios sobrantes."""
    return texto.strip()


def pedir_estado_lectura(mensaje="Estado de lectura (1. leido / 2. no leido): "):
    """Solicita y valida el estado de lectura."""
    while True:
        opcion = input(mensaje).strip()
        if opcion == "1":
            return "leido"
        if opcion == "2":
            return "no leido"
        print("Opción inválida. Escriba 1 para 'leido' o 2 para 'no leido'.")


def agregar_libro():
    """Agrega un nuevo libro a la base de datos."""
    print("\n--- Agregar nuevo libro ---")
    titulo = limpiar_texto(input("Título: "))
    autor = limpiar_texto(input("Autor: "))
    genero = limpiar_texto(input("Género: "))
    estado_lectura = pedir_estado_lectura()

    if not titulo or not autor or not genero:
        print("Todos los campos son obligatorios.")
        return

    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO libros (titulo, autor, genero, estado_lectura) VALUES (?, ?, ?, ?)",
            (titulo, autor, genero, estado_lectura),
        )
        conn.commit()

    print("Libro agregado correctamente.")


def ver_libros():
    """Muestra todos los libros registrados."""
    print("\n--- Listado de libros ---")
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, titulo, autor, genero, estado_lectura FROM libros ORDER BY id")
        libros = cursor.fetchall()

    if not libros:
        print("No hay libros registrados.")
        return

    print(f"{'ID':<5}{'TÍTULO':<30}{'AUTOR':<25}{'GÉNERO':<20}{'ESTADO'}")
    print("-" * 95)
    for libro in libros:
        print(f"{libro[0]:<5}{libro[1]:<30}{libro[2]:<25}{libro[3]:<20}{libro[4]}")


def buscar_libros():
    """Busca libros por título, autor o género."""
    print("\n--- Buscar libros ---")
    criterio = limpiar_texto(input("Escriba título, autor o género a buscar: "))

    if not criterio:
        print("Debe escribir un criterio de búsqueda.")
        return

    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id, titulo, autor, genero, estado_lectura
            FROM libros
            WHERE titulo LIKE ? OR autor LIKE ? OR genero LIKE ?
            ORDER BY id
            """,
            (f"%{criterio}%", f"%{criterio}%", f"%{criterio}%"),
        )
        resultados = cursor.fetchall()

    if not resultados:
        print("No se encontraron libros con ese criterio.")
        return

    print(f"\nSe encontraron {len(resultados)} resultado(s):")
    print(f"{'ID':<5}{'TÍTULO':<30}{'AUTOR':<25}{'GÉNERO':<20}{'ESTADO'}")
    print("-" * 95)
    for libro in resultados:
        print(f"{libro[0]:<5}{libro[1]:<30}{libro[2]:<25}{libro[3]:<20}{libro[4]}")


def obtener_libro_por_id(libro_id):
    """Obtiene un libro por su ID."""
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, titulo, autor, genero, estado_lectura FROM libros WHERE id = ?",
            (libro_id,),
        )
        return cursor.fetchone()


def actualizar_libro():
    """Actualiza la información de un libro existente."""
    print("\n--- Actualizar libro ---")
    ver_libros()

    try:
        libro_id = int(input("\nIngrese el ID del libro a actualizar: ").strip())
    except ValueError:
        print("Debe ingresar un ID válido.")
        return

    libro = obtener_libro_por_id(libro_id)
    if not libro:
        print("No existe un libro con ese ID.")
        return

    print("Deje el campo vacío si no desea cambiarlo.")
    nuevo_titulo = limpiar_texto(input(f"Nuevo título [{libro[1]}]: ")) or libro[1]
    nuevo_autor = limpiar_texto(input(f"Nuevo autor [{libro[2]}]: ")) or libro[2]
    nuevo_genero = limpiar_texto(input(f"Nuevo género [{libro[3]}]: ")) or libro[3]

    cambiar_estado = limpiar_texto(input(f"¿Desea cambiar el estado de lectura actual ({libro[4]})? (s/n): ")).lower()
    if cambiar_estado == "s":
        nuevo_estado = pedir_estado_lectura()
    else:
        nuevo_estado = libro[4]

    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE libros
            SET titulo = ?, autor = ?, genero = ?, estado_lectura = ?
            WHERE id = ?
            """,
            (nuevo_titulo, nuevo_autor, nuevo_genero, nuevo_estado, libro_id),
        )
        conn.commit()

    print("Libro actualizado correctamente.")


def eliminar_libro():
    """Elimina un libro existente."""
    print("\n--- Eliminar libro ---")
    ver_libros()

    try:
        libro_id = int(input("\nIngrese el ID del libro a eliminar: ").strip())
    except ValueError:
        print("Debe ingresar un ID válido.")
        return

    libro = obtener_libro_por_id(libro_id)
    if not libro:
        print("No existe un libro con ese ID.")
        return

    confirmacion = limpiar_texto(input(f"¿Seguro que desea eliminar '{libro[1]}'? (s/n): ")).lower()
    if confirmacion != "s":
        print("Operación cancelada.")
        return

    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM libros WHERE id = ?", (libro_id,))
        conn.commit()

    print("Libro eliminado correctamente.")


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n===== BIBLIOTECA PERSONAL =====")
    print("1. Agregar nuevo libro")
    print("2. Actualizar información de un libro")
    print("3. Eliminar libro existente")
    print("4. Ver listado de libros")
    print("5. Buscar libros")
    print("6. Salir")


def main():
    """Función principal del programa."""
    crear_tabla()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            actualizar_libro()
        elif opcion == "3":
            eliminar_libro()
        elif opcion == "4":
            ver_libros()
        elif opcion == "5":
            buscar_libros()
        elif opcion == "6":
            print("Gracias por usar la biblioteca personal. Hasta luego.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()
