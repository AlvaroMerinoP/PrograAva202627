"""Menú de gestión de la biblioteca de la práctica 5."""

from book import Book
from library import Library
from user import User
from utils import crear_menu, leer_cadena


def mostrar_libros(libros: list[Book], mensaje_vacio: str) -> None:
    """Muestra los datos de cada libro o un mensaje si la lista está vacía."""
    if not libros:
        print(mensaje_vacio)
    for libro in libros:
        print(libro)


def main() -> None:
    """Ejecuta las operaciones del menú hasta que el usuario sale."""
    biblioteca = Library()
    libro = Book("El Quijote", "Cervantes", "libro001")
    ana = User("Ana", "usuario1")
    luis = User("Luis", "usuario2")
    biblioteca.agregar_libro(libro)
    biblioteca.registrar_usuario(ana)
    biblioteca.registrar_usuario(luis)
    for usuario in (ana, luis):
        try:
            biblioteca.prestar_libro(libro.isbn, usuario.id)
        except ValueError:
            print(False)
        else:
            print(True)

    opciones = [
        "Añadir libro",
        "Eliminar libro",
        "Registrar usuario",
        "Realizar préstamo",
        "Realizar devolución",
        "Mostrar todos los libros",
        "Buscar por título o autor",
        "Salir",
    ]
    print("Biblioteca")
    while True:
        try:
            opcion = crear_menu(opciones)
            if opcion == 1:
                titulo = leer_cadena("Título: ")
                autor = leer_cadena("Autor: ")
                libro = Book(titulo, autor, biblioteca.nuevo_id())
                biblioteca.agregar_libro(libro)
                print("Libro añadido.")
                print(libro)
            elif opcion == 2:
                isbn = leer_cadena("ISBN del libro: ")
                biblioteca.eliminar_libro(isbn)
                print("Libro eliminado.")
            elif opcion == 3:
                nombre = leer_cadena("Nombre: ")
                usuario = User(nombre, biblioteca.nuevo_id())
                biblioteca.registrar_usuario(usuario)
                print("Usuario registrado.")
                print(usuario)
            elif opcion in (4, 5):
                isbn = leer_cadena("ISBN del libro: ")
                id_usuario = leer_cadena("ID del usuario: ")
                if opcion == 4:
                    biblioteca.prestar_libro(isbn, id_usuario)
                    print("Préstamo realizado.")
                else:
                    biblioteca.devolver_libro(isbn, id_usuario)
                    print("Devolución realizada.")
            elif opcion == 6:
                mostrar_libros(biblioteca.libros, "El catálogo está vacío.")
            elif opcion == 7:
                consulta = leer_cadena("Parte del título o del autor: ")
                mostrar_libros(
                    biblioteca.buscar_libros(consulta), "No se encontraron libros."
                )
            else:
                break
        except ValueError as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            print()
            break
    print("Programa terminado.")


if __name__ == "__main__":
    main()
