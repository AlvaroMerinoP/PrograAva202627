"""Soluciones de referencia para los nueve ejercicios del Cuadernillo PEL.

Cada sección conserva la numeración del PDF. Ejecuta este archivo sin
argumentos para abrir el menú de tutorías (ejercicio 5) o con el argumento
revision para abrir el menú de revisión de bicicletas (ejercicio 9).
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from argparse import ArgumentParser
from collections.abc import Callable
from functools import wraps
from numbers import Integral
from types import NotImplementedType
from typing import ClassVar, TypeVar


# %% Ejercicio 1. Horario de un taller


class HorarioTaller:
    """Representa un horario con franjas consecutivas de media hora."""

    def __init__(self, inicio: str, fin: str) -> None:
        """Crea un horario tras validar sus dos extremos."""
        self.__inicio = inicio
        self.fin = fin

    @property
    def inicio(self) -> str:
        """Devuelve la hora de apertura."""
        return self.__inicio

    @property
    def fin(self) -> str:
        """Devuelve la hora de cierre."""
        return self.__fin

    @fin.setter
    def fin(self, hora: str) -> None:
        """Guarda una hora de cierre posterior y alineada con las franjas."""
        duracion = self.a_minutos(hora) - self.a_minutos(self.inicio)
        if duracion <= 0 or duracion % 30 != 0:
            raise ValueError("El horario debe abarcar franjas completas de 30 minutos.")
        self.__fin = hora

    @staticmethod
    def a_minutos(hora: str) -> int:
        """Convierte una hora HH:MM a minutos desde medianoche."""
        if not isinstance(hora, str):
            raise ValueError("La hora debe ser una cadena con formato HH:MM.")
        partes = re.fullmatch(r"([0-9]{2}):([0-9]{2})", hora)
        if partes is None:
            raise ValueError("La hora debe tener el formato HH:MM.")

        horas, minutos = map(int, partes.groups())
        if horas >= 24 or minutos >= 60:
            raise ValueError("La hora debe estar entre 00:00 y 23:59.")
        return horas * 60 + minutos

    @classmethod
    def desde_texto(cls, texto: str) -> HorarioTaller:
        """Crea un horario a partir de una cadena HH:MM-HH:MM."""
        if not isinstance(texto, str) or texto.count("-") != 1:
            raise ValueError("El horario debe tener el formato HH:MM-HH:MM.")
        inicio, fin = texto.split("-")
        return cls(inicio, fin)

    def franjas(self) -> list[str]:
        """Devuelve la hora de inicio de cada franja completa."""
        inicio = self.a_minutos(self.inicio)
        fin = self.a_minutos(self.fin)
        horas = []
        for minuto_del_dia in range(inicio, fin, 30):
            hora, minuto = divmod(minuto_del_dia, 60)
            horas.append(f"{hora:02d}:{minuto:02d}")
        return horas


# %% Ejercicio 2. Créditos de impresión


class TrabajoImpresion(ABC):
    """Reúne los datos comunes a todos los tipos de impresión."""

    def __init__(self, usuario: str, paginas: int) -> None:
        """Guarda el usuario y el número de páginas del trabajo."""
        if not isinstance(paginas, Integral) or isinstance(paginas, bool) or paginas <= 0:
            raise ValueError("El número de páginas debe ser un entero positivo.")
        self.__usuario = usuario
        self.__paginas = int(paginas)

    @property
    def usuario(self) -> str:
        """Devuelve el identificador de quien solicita la impresión."""
        return self.__usuario

    @property
    def paginas(self) -> int:
        """Devuelve el número de páginas que se van a imprimir."""
        return self.__paginas

    @abstractmethod
    def creditos(self) -> int:
        """Calcula el coste según el tipo de impresión."""
        raise NotImplementedError

    def __str__(self) -> str:
        """Muestra el usuario y el coste calculado por la clase concreta."""
        return f"{self.usuario} ({self.creditos()} créditos)"


class ImpresionBN(TrabajoImpresion):
    """Impresión en blanco y negro a un crédito por página."""

    def creditos(self) -> int:
        """Devuelve un crédito por cada página."""
        return self.paginas


class ImpresionColor(TrabajoImpresion):
    """Impresión en color con calidad normal o alta."""

    def __init__(self, usuario: str, paginas: int, alta_calidad: bool = False) -> None:
        """Guarda los datos comunes y el ajuste de calidad."""
        super().__init__(usuario, paginas)
        self.__alta_calidad = alta_calidad

    def creditos(self) -> int:
        """Aplica la tarifa por página de la calidad elegida."""
        tarifa = 5 if self.__alta_calidad else 3
        return self.paginas * tarifa


def creditos_por_usuario(trabajos: list[TrabajoImpresion]) -> dict[str, int]:
    """Agrupa por usuario los costes de los trabajos de impresión."""
    totales: dict[str, int] = {}
    for trabajo in trabajos:
        usuario = trabajo.usuario
        totales[usuario] = totales.get(usuario, 0) + trabajo.creditos()
    return totales


# %% Ejercicio 3. Cola de recogida de material


class ColaLlenaError(Exception):
    """La cola carece de plazas para una nueva solicitud."""


class ColaVaciaError(Exception):
    """La cola carece de solicitudes pendientes."""


class ColaRecogida:
    """Organiza las solicitudes de un mostrador por orden de llegada."""

    capacidad: ClassVar[int] = 2

    def __init__(self) -> None:
        """Crea una cola vacía para un mostrador."""
        self.__pendientes: dict[str, str] = {}

    @classmethod
    def fijar_capacidad(cls, n: int) -> None:
        """Actualiza el cupo que consultan todas las colas."""
        if not isinstance(n, Integral) or isinstance(n, bool) or n <= 0:
            raise ValueError("La capacidad debe ser un entero positivo.")
        cls.capacidad = int(n)

    def anadir(self, codigo: str, nombre: str) -> None:
        """Encola una solicitud con código libre si queda plaza."""
        if codigo in self.__pendientes:
            raise ValueError(f"El código {codigo} ya está en la cola.")
        if len(self) >= self.capacidad:
            raise ColaLlenaError("El mostrador tiene el cupo completo.")
        self.__pendientes[codigo] = nombre

    def atender(self) -> tuple[str, str]:
        """Retira y devuelve la solicitud que lleva más tiempo en la cola."""
        if not self.__pendientes:
            raise ColaVaciaError("El mostrador está libre.")
        # El diccionario conserva el orden de inserción de sus claves.
        codigo = next(iter(self.__pendientes))
        return codigo, self.__pendientes.pop(codigo)

    def cancelar(self, codigo: str) -> bool:
        """Retira la solicitud indicada e informa de si existía."""
        return self.__pendientes.pop(codigo, None) is not None

    def __len__(self) -> int:
        """Cuenta las solicitudes pendientes del mostrador."""
        return len(self.__pendientes)


# %% Ejercicio 4. Ocupación de aulas y registro de consultas


class MatrizOcupacion:
    """Almacena filas de aulas y columnas de franjas en el orden recibido."""

    def __init__(self, aulas: list[str], franjas: list[str]) -> None:
        """Crea una matriz de ceros con etiquetas únicas en cada eje."""
        import numpy as np

        if not aulas or not franjas:
            raise ValueError("El informe debe tener al menos un aula y una franja.")
        if len(set(aulas)) != len(aulas) or len(set(franjas)) != len(franjas):
            raise ValueError("Cada eje debe contener etiquetas distintas.")

        self.__aulas = aulas.copy()
        self.__franjas = franjas.copy()
        self.__recuentos = np.zeros((len(aulas), len(franjas)), dtype=np.int64)

    def registrar(self, aula: str, franja: str, personas: int = 1) -> None:
        """Suma el número indicado a la celda del aula y la franja."""
        if aula not in self.__aulas:
            raise KeyError(aula)
        if franja not in self.__franjas:
            raise KeyError(franja)
        if (
            not isinstance(personas, Integral)
            or isinstance(personas, bool)
            or personas <= 0
        ):
            raise ValueError("El número de personas debe ser un entero positivo.")

        fila = self.__aulas.index(aula)
        columna = self.__franjas.index(franja)
        self.__recuentos[fila, columna] += int(personas)

    def ocupacion_por_franja(self) -> dict[str, int]:
        """Suma las filas de cada columna y devuelve los totales por franja."""
        totales = self.__recuentos.sum(axis=0)
        return {franja: int(total) for franja, total in zip(self.__franjas, totales)}

    def __add__(self, otra: object) -> MatrizOcupacion | NotImplementedType:
        """Crea un informe con la suma de dos informes con los mismos ejes."""
        if not isinstance(otra, MatrizOcupacion):
            return NotImplemented
        if self.__aulas != otra.__aulas or self.__franjas != otra.__franjas:
            raise ValueError("Los informes deben tener los mismos ejes en el mismo orden.")

        suma = MatrizOcupacion(self.__aulas, self.__franjas)
        suma.__recuentos = self.__recuentos + otra.__recuentos
        return suma


Resultado = TypeVar("Resultado")


def registrar_consulta(
    funcion: Callable[..., Resultado],
) -> Callable[..., Resultado]:
    """Decora una función para mostrar su nombre y su resultado."""

    @wraps(funcion)
    def envoltorio(*args: object, **kwargs: object) -> Resultado:
        """Ejecuta la función y muestra el resultado si la llamada termina."""
        resultado = funcion(*args, **kwargs)
        print(f"{funcion.__name__} -> {resultado}")
        return resultado

    return envoltorio


@registrar_consulta
def consultar(
    operacion: Callable[..., Resultado], *args: object, **kwargs: object
) -> Resultado:
    """Ejecuta la operación con sus argumentos y devuelve su resultado."""
    return operacion(*args, **kwargs)


# %% Ejercicio 5. Agenda de tutorías


class FranjaTutoria:
    """Gestiona el cupo y el orden de las citas de una hora."""

    def __init__(self, hora: str, cupo: int) -> None:
        """Crea una franja de tutoría con la cola vacía."""
        self.__hora = hora
        self.__cupo = cupo
        self.__pendientes: list[str] = []

    @property
    def hora(self) -> str:
        """Devuelve la hora de inicio de la franja."""
        return self.__hora

    @property
    def plazas_libres(self) -> int:
        """Devuelve el número de plazas que todavía se pueden reservar."""
        return self.__cupo - len(self)

    def reservar(self, id_estudiante: str) -> bool:
        """Añade al estudiante al final de la cola si queda una plaza."""
        if self.plazas_libres == 0:
            return False
        self.__pendientes.append(id_estudiante)
        return True

    def retirar(self, id_estudiante: str) -> None:
        """Retira una reserva existente al reprogramarla."""
        self.__pendientes.remove(id_estudiante)

    def atender(self) -> str | None:
        """Retira y devuelve el primer identificador de la cola, o None."""
        if not self.__pendientes:
            return None
        return self.__pendientes.pop(0)

    def __contains__(self, id_estudiante: str) -> bool:
        """Indica si el estudiante tiene una reserva en esta franja."""
        return id_estudiante in self.__pendientes

    def __len__(self) -> int:
        """Cuenta las citas pendientes en esta franja."""
        return len(self.__pendientes)


class AgendaTutor:
    """Coordina las franjas y las citas pendientes de un tutor."""

    def __init__(self, codigo: str, franjas: list[str], cupo: int = 2) -> None:
        """Crea una franja por cada hora y las ordena cronológicamente."""
        self.__codigo = codigo
        self.__franjas = {hora: FranjaTutoria(hora, cupo) for hora in sorted(franjas)}

    @property
    def codigo(self) -> str:
        """Devuelve el identificador del tutor."""
        return self.__codigo

    def _franja_del_estudiante(self, id_estudiante: str) -> FranjaTutoria | None:
        """Busca la franja de la reserva pendiente del estudiante."""
        for franja in self.__franjas.values():
            if id_estudiante in franja:
                return franja
        return None

    def reservar(self, id_estudiante: str, hora: str) -> bool:
        """Intenta reservar una plaza para un estudiante sin cita."""
        franja = self.__franjas.get(hora)
        if franja is None or self._franja_del_estudiante(id_estudiante) is not None:
            return False
        return franja.reservar(id_estudiante)

    def reprogramar(self, id_estudiante: str, nueva_hora: str) -> bool:
        """Traslada una cita a otra franja con una plaza libre."""
        origen = self._franja_del_estudiante(id_estudiante)
        destino = self.__franjas.get(nueva_hora)
        if origen is None or destino is None or origen is destino:
            return False

        # Reserva la nueva plaza antes de liberar la anterior.
        if not destino.reservar(id_estudiante):
            return False
        origen.retirar(id_estudiante)
        return True

    def atender(self) -> tuple[str, str] | None:
        """Atiende la primera cita pendiente por hora y orden de reserva."""
        for franja in self.__franjas.values():
            id_estudiante = franja.atender()
            if id_estudiante is not None:
                return franja.hora, id_estudiante
        return None

    def estado(self) -> list[tuple[str, int, int]]:
        """Devuelve las citas pendientes y plazas libres por hora."""
        return [
            (franja.hora, len(franja), franja.plazas_libres)
            for franja in self.__franjas.values()
        ]


class CentroTutorias:
    """Registra tutores y asigna cada estudiante a su agenda."""

    def __init__(self) -> None:
        """Crea los registros vacíos del centro."""
        self.__tutores: dict[str, AgendaTutor] = {}
        self.__asignaciones: dict[str, AgendaTutor] = {}

    def registrar_tutor(self, tutor: AgendaTutor) -> None:
        """Añade un tutor con un código libre."""
        if tutor.codigo in self.__tutores:
            raise ValueError(f"El tutor {tutor.codigo} ya está registrado.")
        self.__tutores[tutor.codigo] = tutor

    def alta_estudiante(self, id_estudiante: str, codigo_tutor: str) -> None:
        """Asigna un estudiante nuevo a un tutor registrado."""
        if id_estudiante in self.__asignaciones:
            raise ValueError(f"El estudiante {id_estudiante} ya está registrado.")
        tutor = self.__tutores.get(codigo_tutor)
        if tutor is None:
            raise ValueError(f"Código de tutor desconocido ({codigo_tutor}).")
        self.__asignaciones[id_estudiante] = tutor

    def reservar(self, id_estudiante: str, hora: str) -> bool:
        """Intenta reservar una franja con el tutor asignado."""
        tutor = self.__asignaciones.get(id_estudiante)
        if tutor is None:
            return False
        return tutor.reservar(id_estudiante, hora)

    def reprogramar(self, id_estudiante: str, nueva_hora: str) -> bool:
        """Intenta mover la cita en la agenda del mismo tutor."""
        tutor = self.__asignaciones.get(id_estudiante)
        if tutor is None:
            return False
        return tutor.reprogramar(id_estudiante, nueva_hora)

    def atender(self, codigo_tutor: str) -> tuple[str, str] | None:
        """Atiende la siguiente cita del tutor indicado."""
        return self.__tutores[codigo_tutor].atender()

    def estado(self, codigo_tutor: str) -> list[tuple[str, int, int]]:
        """Consulta las franjas y su ocupación para un tutor."""
        return self.__tutores[codigo_tutor].estado()


def main_tutorias() -> None:
    """Abre el menú de tutorías con dos tutores y cuatro estudiantes."""
    centro = CentroTutorias()
    centro.registrar_tutor(AgendaTutor("T1", ["10:00", "09:30"]))
    centro.registrar_tutor(AgendaTutor("T2", ["10:30"], cupo=1))
    for estudiante in ("E1", "E2", "E3"):
        centro.alta_estudiante(estudiante, "T1")
    centro.alta_estudiante("E4", "T2")

    print("T1 tiene asignados a E1, E2 y E3. T2 tiene asignado a E4.")
    menu = (
        "\n1. Reservar\n2. Reprogramar\n3. Atender\n"
        "4. Consultar el estado\n0. Salir"
    )
    while True:
        print(menu)
        try:
            opcion = input("Elige una opción > ").strip()
            if opcion == "0":
                return
            if opcion in ("1", "2"):
                estudiante = input("Código de estudiante > ").strip().upper()
                hora = input("Hora (HH:MM) > ").strip()
                if opcion == "1":
                    exito = centro.reservar(estudiante, hora)
                    confirmacion = "Reserva confirmada."
                else:
                    exito = centro.reprogramar(estudiante, hora)
                    confirmacion = "Reserva reprogramada."
                print(confirmacion if exito else "Comprueba el código, la cita y la franja.")
            elif opcion in ("3", "4"):
                tutor = input("Código de tutor > ").strip().upper()
                if opcion == "3":
                    cita = centro.atender(tutor)
                    if cita is None:
                        print("Agenda vacía.")
                    else:
                        hora, estudiante = cita
                        print(f"{hora} — Estudiante {estudiante} atendido.")
                else:
                    for hora, pendientes, libres in centro.estado(tutor):
                        print(f"{hora} — {pendientes} pendientes y {libres} plazas libres.")
            else:
                print("Opción no válida.")
        except KeyError as error:
            print(f"Código de tutor desconocido ({error.args[0]}).")
        except (EOFError, KeyboardInterrupt):
            print()
            return


# %% Ejercicio 6. Marcador de partido


class Marcador:
    """Lleva los tantos del equipo local y del visitante."""

    def __init__(self, local: str, visitante: str) -> None:
        """Crea un marcador con ambos equipos a cero."""
        self.__local = local
        self.__visitante = visitante
        self.__tantos_local = 0
        self.__tantos_visitante = 0

    @property 
    def local(self) -> str:
        """Devuelve el nombre del equipo local."""
        return self.__local

    @property
    def visitante(self) -> str:
        """Devuelve el nombre del equipo visitante."""
        return self.__visitante

    def anotar(self, equipo: str, puntos: int = 1) -> None:
        """Suma los puntos al equipo que coincide con el nombre indicado."""
        if not isinstance(puntos, Integral) or isinstance(puntos, bool) or puntos <= 0:
            raise ValueError("Los puntos deben ser un entero positivo.")
        if equipo == self.local:
            self.__tantos_local += int(puntos)
        elif equipo == self.visitante:
            self.__tantos_visitante += int(puntos)
        else:
            raise ValueError(f"Equipo desconocido ({equipo}).")

    def resultado(self) -> tuple[int, int]:
        """Devuelve los tantos del local y del visitante, en ese orden."""
        return self.__tantos_local, self.__tantos_visitante

    def __str__(self) -> str:
        """Muestra los nombres de los equipos junto con el resultado."""
        tantos_local, tantos_visitante = self.resultado()
        return f"{self.local} {tantos_local} - {tantos_visitante} {self.visitante}"


# %% Ejercicio 7. Figuras de un plano


class Figura(ABC):
    """Reúne la interfaz y la etiqueta de las figuras de un plano."""

    def __init__(self, etiqueta: str) -> None:
        """Guarda la etiqueta de la figura."""
        self.__etiqueta = etiqueta

    @property
    def etiqueta(self) -> str:
        """Devuelve la etiqueta de la figura."""
        return self.__etiqueta

    @abstractmethod
    def area(self) -> float:
        """Calcula el área según la figura concreta."""
        raise NotImplementedError

    def __str__(self) -> str:
        """Muestra la etiqueta y el área con dos decimales."""
        return f"{self.etiqueta} ({self.area():.2f})"


class Rectangulo(Figura):
    """Rectángulo definido por su base y su altura."""

    def __init__(self, etiqueta: str, base: float, altura: float) -> None:
        """Guarda la etiqueta y las dimensiones del rectángulo."""
        super().__init__(etiqueta)
        self.__base = base
        self.__altura = altura

    def area(self) -> float:
        """Devuelve el producto de la base por la altura."""
        return float(self.__base * self.__altura)


class TrianguloRectangulo(Figura):
    """Triángulo rectángulo definido por las longitudes de sus catetos."""

    def __init__(self, etiqueta: str, cateto_a: float, cateto_b: float) -> None:
        """Guarda la etiqueta y los dos catetos del triángulo."""
        super().__init__(etiqueta)
        self.__cateto_a = cateto_a
        self.__cateto_b = cateto_b

    def area(self) -> float:
        """Devuelve la mitad del producto de los catetos."""
        return self.__cateto_a * self.__cateto_b / 2


# %% Ejercicio 8. Armario de paquetería


class Paquete:
    """Identifica un paquete por su código."""

    def __init__(self, codigo: str) -> None:
        """Guarda el código del paquete."""
        self.__codigo = codigo

    @property
    def codigo(self) -> str:
        """Devuelve el código del paquete."""
        return self.__codigo


class Taquilla:
    """Guarda como máximo un paquete en una taquilla numerada."""

    def __init__(self, numero: int) -> None:
        """Crea una taquilla vacía con el número indicado."""
        self.__numero = numero
        self.__paquete: Paquete | None = None

    @property
    def numero(self) -> int:
        """Devuelve el número de la taquilla."""
        return self.__numero

    @property
    def paquete(self) -> Paquete | None:
        """Devuelve el paquete guardado o None si está libre."""
        return self.__paquete

    def guardar(self, paquete: Paquete) -> bool:
        """Guarda el paquete si la taquilla está libre."""
        if self.__paquete is not None:
            return False
        self.__paquete = paquete
        return True

    def retirar(self) -> Paquete | None:
        """Devuelve el paquete guardado y deja libre la taquilla."""
        paquete = self.__paquete
        self.__paquete = None
        return paquete


class Armario:
    """Crea y administra las taquillas que componen un armario."""

    def __init__(self, cantidad: int) -> None:
        """Crea las taquillas vacías numeradas a partir de uno."""
        if (
            not isinstance(cantidad, Integral)
            or isinstance(cantidad, bool)
            or cantidad <= 0
        ):
            raise ValueError("La cantidad de taquillas debe ser un entero positivo.")
        self.__taquillas: dict[int, Taquilla] = {
            numero: Taquilla(numero) for numero in range(1, int(cantidad) + 1)
        }

    def guardar(self, paquete: Paquete) -> int | None:
        """Guarda el paquete en la primera taquilla libre y devuelve su número."""
        for taquilla in self.__taquillas.values():
            guardado = taquilla.paquete
            if guardado is not None and guardado.codigo == paquete.codigo:
                raise ValueError(f"Ya hay un paquete con el código {paquete.codigo}.")

        for taquilla in self.__taquillas.values():
            if taquilla.guardar(paquete):
                return taquilla.numero
        return None

    def retirar(self, numero: int) -> Paquete | None:
        """Retira el paquete de la taquilla indicada."""
        return self.__taquillas[numero].retirar()

    def libres(self) -> list[int]:
        """Devuelve los números de las taquillas libres en orden ascendente."""
        return [
            taquilla.numero
            for taquilla in self.__taquillas.values()
            if taquilla.paquete is None
        ]


# %% Ejercicio 9. Centro de revisión de bicicletas


class Bicicleta(ABC):
    """Define el código y la operación de cálculo del coste de revisión."""

    def __init__(self, codigo: str) -> None:
        """Guarda el código de la bicicleta."""
        self.__codigo = codigo

    @property
    def codigo(self) -> str:
        """Devuelve el código de la bicicleta."""
        return self.__codigo

    @abstractmethod
    def coste_revision(self) -> int:
        """Calcula el coste de la revisión en euros."""
        raise NotImplementedError


class Urbana(Bicicleta):
    """Bicicleta urbana cuya tarifa depende del número de marchas."""

    def __init__(self, codigo: str, marchas: int) -> None:
        """Guarda el código y un número positivo de marchas."""
        if not isinstance(marchas, Integral) or isinstance(marchas, bool) or marchas <= 0:
            raise ValueError("El número de marchas debe ser un entero positivo.")
        super().__init__(codigo)
        self.__marchas = int(marchas)

    def coste_revision(self) -> int:
        """Cobra 12 euros hasta siete marchas y 15 a partir de ocho."""
        return 12 if self.__marchas <= 7 else 15


class Electrica(Bicicleta):
    """Bicicleta eléctrica con revisión de batería opcional."""

    def __init__(self, codigo: str, revisar_bateria: bool) -> None:
        """Guarda el código y si hay que revisar la batería."""
        super().__init__(codigo)
        self.__revisar_bateria = revisar_bateria

    def coste_revision(self) -> int:
        """Cobra 20 euros más seis si se revisa la batería."""
        return 26 if self.__revisar_bateria else 20


class FranjaLlenaError(Exception):
    """La franja ha alcanzado o superado el cupo."""


class FranjaVaciaError(Exception):
    """La franja carece de citas pendientes."""


class FranjaRevision:
    """Guarda por orden de reserva las bicicletas de una franja."""

    cupo: ClassVar[int] = 2

    def __init__(self, hora: str) -> None:
        """Crea una franja vacía para la hora indicada."""
        self.__hora = hora
        self.__reservas: dict[str, Bicicleta] = {}

    @property
    def hora(self) -> str:
        """Devuelve la hora de inicio de la franja."""
        return self.__hora

    @classmethod
    def fijar_cupo(cls, n: int) -> None:
        """Actualiza el cupo compartido, incluidas las franjas existentes."""
        if not isinstance(n, Integral) or isinstance(n, bool) or n <= 0:
            raise ValueError("El cupo debe ser un entero positivo.")
        cls.cupo = int(n)

    def encolar(self, bicicleta: Bicicleta) -> None:
        """Añade una bicicleta al final de la cola si queda una plaza."""
        codigo = bicicleta.codigo
        if codigo in self.__reservas:
            raise ValueError(f"La bicicleta {codigo} ya tiene una cita en esta franja.")
        if len(self) >= self.cupo:
            raise FranjaLlenaError(f"La franja de las {self.hora} está llena.")
        self.__reservas[codigo] = bicicleta

    def primera(self) -> Bicicleta:
        """Devuelve la primera bicicleta pendiente de la franja."""
        if not self.__reservas:
            raise FranjaVaciaError(f"La franja de las {self.hora} está vacía.")
        return next(iter(self.__reservas.values()))

    def atender(self) -> Bicicleta:
        """Retira y devuelve la primera bicicleta por orden de reserva."""
        bicicleta = self.primera()
        del self.__reservas[bicicleta.codigo]
        return bicicleta

    def retirar(self, codigo: str) -> bool:
        """Cancela la cita indicada y devuelve si existía."""
        return self.__reservas.pop(codigo, None) is not None

    def __len__(self) -> int:
        """Cuenta las citas pendientes en la franja."""
        return len(self.__reservas)

    def __contains__(self, codigo: str) -> bool:
        """Indica si el código corresponde a una bicicleta pendiente."""
        return codigo in self.__reservas

    def __getitem__(self, codigo: str) -> Bicicleta:
        """Devuelve la bicicleta que tiene una cita con ese código."""
        return self.__reservas[codigo]

    def plazas_libres(self) -> int:
        """Calcula las plazas disponibles con un mínimo de cero."""
        return max(0, self.cupo - len(self))


class PuestoRevision:
    """Organiza las franjas y la facturación de un puesto de revisión."""

    def __init__(self, codigo: str, inicio: str, fin: str) -> None:
        """Valida el horario y genera las franjas en orden cronológico."""
        horario = HorarioTaller(inicio, fin)
        # La duración ya es múltiplo de 30, así que basta con alinear el inicio.
        if HorarioTaller.a_minutos(inicio) % 30 != 0:
            raise ValueError("Los minutos de inicio y fin deben ser 00 o 30.")

        self.__codigo = codigo
        self.__franjas = {hora: FranjaRevision(hora) for hora in horario.franjas()}
        self.__cobrado = 0

    @property
    def codigo(self) -> str:
        """Devuelve el código del puesto."""
        return self.__codigo

    def _franja_de_la_bicicleta(self, codigo_bici: str) -> FranjaRevision | None:
        """Busca la franja donde la bicicleta tiene una cita pendiente."""
        for franja in self.__franjas.values():
            if codigo_bici in franja:
                return franja
        return None

    def reservar(self, bicicleta: Bicicleta, hora: str) -> bool:
        """Reserva una plaza para una bicicleta sin citas pendientes."""
        franja = self.__franjas.get(hora)
        if franja is None or self._franja_de_la_bicicleta(bicicleta.codigo) is not None:
            return False
        try:
            franja.encolar(bicicleta)
        except FranjaLlenaError:
            return False
        return True

    def mover(self, codigo_bici: str, nueva_hora: str) -> bool:
        """Traslada una cita al final de la cola de otra franja."""
        origen = self._franja_de_la_bicicleta(codigo_bici)
        destino = self.__franjas.get(nueva_hora)
        if origen is None or destino is None or origen is destino:
            return False

        # La cita original se conserva hasta que se confirma la nueva plaza.
        try:
            destino.encolar(origen[codigo_bici])
        except FranjaLlenaError:
            return False
        origen.retirar(codigo_bici)
        return True

    def cancelar(self, codigo_bici: str) -> bool:
        """Retira la cita de la bicicleta si sigue pendiente."""
        franja = self._franja_de_la_bicicleta(codigo_bici)
        if franja is None:
            return False
        return franja.retirar(codigo_bici)

    def atender(self) -> tuple[str, str, int] | None:
        """Atiende y cobra la primera cita pendiente por hora y reserva."""
        for franja in self.__franjas.values():
            if len(franja):
                bicicleta = franja.primera()
                coste = bicicleta.coste_revision()
                franja.atender()
                self.__cobrado += coste
                return franja.hora, bicicleta.codigo, coste
        return None

    def estado(self) -> list[tuple[str, int, int]]:
        """Devuelve la hora, las citas pendientes y las plazas por franja."""
        return [
            (franja.hora, len(franja), franja.plazas_libres())
            for franja in self.__franjas.values()
        ]

    def total_cobrado(self) -> int:
        """Devuelve los euros cobrados por las citas atendidas."""
        return self.__cobrado


class CentroRevision:
    """Registra puestos y asigna cada bicicleta a un puesto de revisión."""

    def __init__(self) -> None:
        """Crea los registros vacíos del centro."""
        self.__puestos: dict[str, PuestoRevision] = {}
        self.__bicicletas: dict[str, tuple[Bicicleta, PuestoRevision]] = {}

    def alta_puesto(self, puesto: PuestoRevision) -> None:
        """Registra un puesto con un código libre."""
        if puesto.codigo in self.__puestos:
            raise ValueError(f"El puesto {puesto.codigo} ya está registrado.")
        self.__puestos[puesto.codigo] = puesto

    def alta_bicicleta(self, bicicleta: Bicicleta, codigo_puesto: str) -> None:
        """Registra una bicicleta y su puesto asignado."""
        if bicicleta.codigo in self.__bicicletas:
            raise ValueError(f"La bicicleta {bicicleta.codigo} ya está registrada.")
        puesto = self.__puestos[codigo_puesto]
        self.__bicicletas[bicicleta.codigo] = bicicleta, puesto

    def reservar(self, codigo_bici: str, hora: str) -> bool:
        """Reserva una franja en el puesto asignado a la bicicleta."""
        registro = self.__bicicletas.get(codigo_bici)
        if registro is None:
            return False
        bicicleta, puesto = registro
        return puesto.reservar(bicicleta, hora)

    def mover(self, codigo_bici: str, nueva_hora: str) -> bool:
        """Mueve la cita en el puesto asignado a la bicicleta."""
        registro = self.__bicicletas.get(codigo_bici)
        if registro is None:
            return False
        _, puesto = registro
        return puesto.mover(codigo_bici, nueva_hora)

    def cancelar(self, codigo_bici: str) -> bool:
        """Cancela la cita de la bicicleta si existe."""
        registro = self.__bicicletas.get(codigo_bici)
        if registro is None:
            return False
        _, puesto = registro
        return puesto.cancelar(codigo_bici)

    def atender(self, codigo_puesto: str) -> tuple[str, str, int] | None:
        """Atiende y cobra la siguiente cita del puesto indicado."""
        return self.__puestos[codigo_puesto].atender()

    def estado(self, codigo_puesto: str) -> list[tuple[str, int, int]]:
        """Consulta la ocupación de todas las franjas de un puesto."""
        return self.__puestos[codigo_puesto].estado()

    def total_cobrado(self, codigo_puesto: str) -> int:
        """Consulta el total cobrado por un puesto."""
        return self.__puestos[codigo_puesto].total_cobrado()


def main_revision() -> None:
    """Abre el menú de revisiones con un centro inicialmente vacío."""

    def leer_entero(mensaje: str) -> int:
        """Lee un entero de la consola."""
        try:
            return int(input(mensaje).strip())
        except ValueError:
            raise ValueError("Introduce un número entero.") from None

    centro = CentroRevision()
    menu = (
        "\n1. Alta de puesto\n2. Alta de bicicleta\n3. Cambiar el cupo\n"
        "4. Reservar\n5. Mover una cita\n6. Cancelar\n7. Atender\n"
        "8. Consultar el estado y el total cobrado\n0. Salir"
    )
    while True:
        print(menu)
        try:
            opcion = input("Elige una opción > ").strip()
            if opcion == "0":
                return
            elif opcion == "1":
                codigo_puesto = input("Código de puesto > ").strip()
                inicio = input("Hora de inicio (HH:MM) > ").strip()
                fin = input("Hora de fin (HH:MM) > ").strip()
                centro.alta_puesto(PuestoRevision(codigo_puesto, inicio, fin))
                print("Puesto registrado.")
            elif opcion == "2":
                tipo = input("Tipo de bicicleta (1. Urbana / 2. Eléctrica) > ").strip()
                if tipo not in ("1", "2"):
                    raise ValueError("Elige un tipo de bicicleta válido.")

                codigo_bici = input("Código de bicicleta > ").strip()
                if not codigo_bici:
                    raise ValueError("Introduce un código de bicicleta.")
                codigo_puesto = input("Código de puesto > ").strip()
                bicicleta: Bicicleta
                if tipo == "1":
                    bicicleta = Urbana(codigo_bici, leer_entero("Número de marchas > "))
                else:
                    revisar = input("¿Revisar la batería? (s/n) > ").strip().lower()
                    if revisar not in ("s", "n"):
                        raise ValueError("Responde s o n para la revisión de la batería.")
                    bicicleta = Electrica(codigo_bici, revisar == "s")
                centro.alta_bicicleta(bicicleta, codigo_puesto)
                print("Bicicleta registrada.")
            elif opcion == "3":
                FranjaRevision.fijar_cupo(leer_entero("Nuevo cupo > "))
                print("Cupo actualizado.")
            elif opcion == "4":
                codigo_bici = input("Código de bicicleta > ").strip()
                hora = input("Hora (HH:MM) > ").strip()
                if centro.reservar(codigo_bici, hora):
                    print("Reserva confirmada.")
                else:
                    print("No se pudo reservar. Comprueba el código, la cita y la franja.")
            elif opcion == "5":
                codigo_bici = input("Código de bicicleta > ").strip()
                nueva_hora = input("Nueva hora (HH:MM) > ").strip()
                if centro.mover(codigo_bici, nueva_hora):
                    print("Cita reprogramada.")
                else:
                    print("No se pudo mover la cita. Comprueba el código y la franja.")
            elif opcion == "6":
                codigo_bici = input("Código de bicicleta > ").strip()
                if centro.cancelar(codigo_bici):
                    print("Cita cancelada.")
                else:
                    print("No hay una cita pendiente para ese código.")
            elif opcion == "7":
                codigo_puesto = input("Código de puesto > ").strip()
                cita = centro.atender(codigo_puesto)
                if cita is None:
                    print("El puesto no tiene citas pendientes.")
                else:
                    hora, codigo_bici, coste = cita
                    print(f"Cita de {codigo_bici} atendida a las {hora} por {coste} €.")
            elif opcion == "8":
                codigo_puesto = input("Código de puesto > ").strip()
                for hora, pendientes, libres in centro.estado(codigo_puesto):
                    print(f"{hora} — Citas pendientes ({pendientes}), plazas libres ({libres}).")
                total = centro.total_cobrado(codigo_puesto)
                print(f"El puesto {codigo_puesto} ha cobrado {total} €.")
            else:
                print("Opción no válida.")
        except ValueError as error:
            print(error)
        except KeyError as error:
            print(f"Código de puesto desconocido ({error.args[0]}).")
        except (EOFError, KeyboardInterrupt):
            print()
            return


if __name__ == "__main__":
    parser = ArgumentParser(description="Menús de los ejercicios del Cuadernillo PEL.")
    parser.add_argument(
        "programa",
        nargs="?",
        choices=("tutorias", "revision"),
        default="tutorias",
        help="menú que se abrirá (tutorias por defecto)",
    )
    if parser.parse_args().programa == "revision":
        main_revision()
    else:
        main_tutorias()
