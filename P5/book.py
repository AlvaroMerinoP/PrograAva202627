"""Libros del catálogo de la biblioteca."""


class Book:
    """Representa un libro con un ISBN de solo lectura y un estado de préstamo."""

    def __init__(
        self, titulo: str, autor: str, isbn: str, estado: str = "disponible"
    ) -> None:
        """Inicializa un libro, disponible por defecto."""
        self.__titulo = titulo
        self.__autor = autor
        self.__isbn = isbn
        self.estado = estado

    @property
    def titulo(self) -> str:
        """Devuelve el título del libro."""
        return self.__titulo

    @titulo.setter
    def titulo(self, titulo: str) -> None:
        """Actualiza el título del libro."""
        self.__titulo = titulo

    @property
    def autor(self) -> str:
        """Devuelve el autor del libro."""
        return self.__autor

    @autor.setter
    def autor(self, autor: str) -> None:
        """Actualiza el autor del libro."""
        self.__autor = autor

    @property
    def isbn(self) -> str:
        """Devuelve el identificador del libro."""
        return self.__isbn

    @property
    def estado(self) -> str:
        """Indica si el libro está disponible o prestado."""
        return self.__estado

    @estado.setter
    def estado(self, estado: str) -> None:
        """Cambia el estado a disponible o prestado."""
        if estado not in ("disponible", "prestado"):
            raise ValueError("El estado del libro debe ser disponible o prestado.")
        self.__estado = estado

    def __str__(self) -> str:
        """Devuelve el título, el autor, el ISBN y el estado."""
        return (
            f"Título: {self.titulo} | Autor: {self.autor} | "
            f"ISBN: {self.isbn} | Estado: {self.estado}"
        )
