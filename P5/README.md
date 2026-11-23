# Práctica 5

Los dos ejercicios del [enunciado](Practica5.pdf) se ejecutan desde `P5` con Python 3.10 o posterior.

```sh
python3 ejercicio1.py
python3 main.py
```

## Ejercicio 1

`math_operation` recibe las operaciones lambda y sus argumentos posicionales o de palabra clave. El decorador `operation_logger` muestra la operación, las entradas y el resultado. Si el divisor es cero, `math_operation` muestra un error y devuelve `None`.

## Ejercicio 2

El menú permite añadir, eliminar, prestar, devolver y listar libros, registrar usuarios y buscar por una parte del título o del autor sin distinguir mayúsculas. Cada alta muestra el identificador generado, que sirve como ISBN interno para los libros y como ID para los usuarios. Los libros nuevos están disponibles. Para retirar un libro prestado del catálogo, primero debe devolverlo el usuario que lo tiene.

Los datos se guardan en memoria durante la ejecución. `utils.py` conserva las funciones de entrada de la práctica 4 y añade `generar_id`, que toma los primeros ocho caracteres de un UUID4. La biblioteca repite la generación si el identificador ya está en uso.

### Diagrama de clases UML

```mermaid
classDiagram
    class Book {
        -str __titulo
        -str __autor
        -str __isbn
        -str __estado
        +str titulo
        +str autor
        +str isbn
        +str estado
        +__init__(titulo, autor, isbn, estado)
        +__str__() str
    }
    class User {
        -str __nombre
        -str __id
        -list~Book~ __libros_prestados
        +str nombre
        +str id
        +list~Book~ libros_prestados
        +__init__(nombre, id_usuario)
        #_anotar_prestamo(libro)
        #_anotar_devolucion(libro)
        +__str__() str
    }
    class Library {
        -dict __libros
        -dict __usuarios
        +list~Book~ libros
        +__init__()
        +nuevo_id() str
        +agregar_libro(libro)
        +eliminar_libro(isbn)
        +registrar_usuario(usuario)
        +prestar_libro(isbn, id_usuario)
        +devolver_libro(isbn, id_usuario)
        +buscar_libros(texto) list~Book~
        #_obtener_libro(isbn) Book
        #_obtener_usuario(id_usuario) User
    }
    Library "1" o-- "0..*" Book : cataloga
    Library "1" o-- "0..*" User : registra
    User "0..1" --> "0..*" Book : tiene en préstamo
```

`Book` expone `titulo`, `autor` y `estado` con getter y setter, e `isbn` como propiedad de solo lectura. Las propiedades de `User` son de solo lectura. La biblioteca actualiza tanto el estado del libro como la lista de préstamos del usuario.
