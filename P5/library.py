"""Catálogo, usuarios y préstamos de la biblioteca."""

from book import Book
from user import User
from utils import generar_id


class Library:
    """Mantiene el catálogo y el registro de usuarios durante la ejecución."""

    def __init__(self) -> None:
        """Crea una biblioteca con el catálogo y el registro vacíos."""
        self.__libros: dict[str, Book] = {}
        self.__usuarios: dict[str, User] = {}

    @property
    def libros(self) -> list[Book]:
        """Devuelve los libros del catálogo en orden de alta."""
        return list(self.__libros.values())

    def nuevo_id(self) -> str:
        """Genera un identificador libre en el catálogo y el registro."""
        return generar_id(self.__libros.keys() | self.__usuarios.keys())

    def agregar_libro(self, libro: Book) -> None:
        """Incorpora un libro con un ISBN que aún no está en el catálogo."""
        if libro.isbn in self.__libros:
            raise ValueError(f"Ya existe un libro con el ISBN {libro.isbn}.")
        self.__libros[libro.isbn] = libro

    def eliminar_libro(self, isbn: str) -> None:
        """Retira del catálogo un libro que esté disponible."""
        libro = self._obtener_libro(isbn)
        if libro.estado == "prestado":
            raise ValueError("Devuelve el libro antes de eliminarlo.")
        del self.__libros[isbn]

    def registrar_usuario(self, usuario: User) -> None:
        """Incorpora un usuario cuyo ID aún no está registrado."""
        if usuario.id in self.__usuarios:
            raise ValueError(f"Ya existe un usuario con el ID {usuario.id}.")
        self.__usuarios[usuario.id] = usuario

    def prestar_libro(self, isbn: str, id_usuario: str) -> None:
        """Presta un libro disponible a un usuario registrado."""
        libro = self._obtener_libro(isbn)
        usuario = self._obtener_usuario(id_usuario)
        if libro.estado == "prestado":
            raise ValueError("El libro ya está prestado.")
        usuario._anotar_prestamo(libro)
        libro.estado = "prestado"

    def devolver_libro(self, isbn: str, id_usuario: str) -> None:
        """Devuelve un libro que está en préstamo al usuario indicado."""
        libro = self._obtener_libro(isbn)
        usuario = self._obtener_usuario(id_usuario)
        if libro not in usuario.libros_prestados:
            raise ValueError("Este usuario no tiene ese libro en préstamo.")
        usuario._anotar_devolucion(libro)
        libro.estado = "disponible"

    def buscar_libros(self, texto: str) -> list[Book]:
        """Busca coincidencias parciales en título o autor sin distinguir mayúsculas."""
        consulta = texto.casefold()
        return [
            libro
            for libro in self.__libros.values()
            if consulta in libro.titulo.casefold() or consulta in libro.autor.casefold()
        ]

    def _obtener_libro(self, isbn: str) -> Book:
        """Busca un libro por ISBN y da un error si no figura en el catálogo."""
        libro = self.__libros.get(isbn)
        if libro is None:
            raise ValueError(f"No se encuentra un libro con el ISBN {isbn}.")
        return libro

    def _obtener_usuario(self, id_usuario: str) -> User:
        """Busca un usuario por ID y da un error si no está registrado."""
        usuario = self.__usuarios.get(id_usuario)
        if usuario is None:
            raise ValueError(f"No se encuentra un usuario con el ID {id_usuario}.")
        return usuario
