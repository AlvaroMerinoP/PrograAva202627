"""Usuarios y libros que tienen en préstamo."""

from book import Book


class User:
    """Representa a un usuario registrado en la biblioteca."""

    def __init__(self, nombre: str, id_usuario: str) -> None:
        """Inicializa un usuario sin préstamos."""
        self.__nombre = nombre
        self.__id = id_usuario
        self.__libros_prestados: list[Book] = []

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del usuario."""
        return self.__nombre

    @property
    def id(self) -> str:
        """Devuelve el identificador del usuario."""
        return self.__id

    @property
    def libros_prestados(self) -> list[Book]:
        """Devuelve una copia de la lista de libros prestados al usuario."""
        return self.__libros_prestados.copy()

    def _anotar_prestamo(self, libro: Book) -> None:
        """Añade a la lista un préstamo validado por la biblioteca."""
        self.__libros_prestados.append(libro)

    def _anotar_devolucion(self, libro: Book) -> None:
        """Quita de la lista un préstamo devuelto a la biblioteca."""
        self.__libros_prestados.remove(libro)

    def __str__(self) -> str:
        """Devuelve el nombre, el ID y los libros prestados."""
        libros = ", ".join(
            f"{libro.titulo} ({libro.isbn})" for libro in self.__libros_prestados
        )
        return (
            f"Nombre: {self.nombre} | ID: {self.id} | "
            f"Libros prestados: {libros or 'ninguno'}"
        )
