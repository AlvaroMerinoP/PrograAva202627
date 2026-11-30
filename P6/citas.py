"""Citas de una franja de consulta de 30 minutos."""

from typing import ClassVar

from paciente import Paciente


class PeriodoCompletoError(Exception):
    """La franja de consulta ha alcanzado su cupo de pacientes."""


class SinPacientesError(Exception):
    """La franja de consulta está vacía."""


class Citas:
    """Guarda los pacientes citados en una franja en orden de solicitud."""

    citas_por_periodo: ClassVar[int] = 5

    def __init__(self, hora: str) -> None:
        """Crea una franja sin citas para la hora indicada."""
        self.__hora: str = hora
        self.__pacientes_citados: dict[str, Paciente] = {}

    @property
    def hora(self) -> str:
        """Devuelve la hora de inicio de la franja."""
        return self.__hora

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Reserva una plaza y señala los periodos completos o las citas duplicadas."""
        if self.plazas_disponibles() == 0:
            raise PeriodoCompletoError(f"El periodo de las {self.hora} está completo.")
        if self.tiene_paciente(paciente.identif):
            raise ValueError("El paciente ya tiene una cita en este periodo.")
        self.__pacientes_citados[paciente.identif] = paciente

    def siguiente_paciente(self) -> Paciente:
        """Retira y devuelve al primer paciente citado en la franja."""
        if not self.__pacientes_citados:
            raise SinPacientesError(f"No hay pacientes citados a las {self.hora}.")
        primer_identif = next(iter(self.__pacientes_citados))
        return self.__pacientes_citados.pop(primer_identif)

    def num_pacientes_citados(self) -> int:
        """Devuelve el número de citas pendientes de la franja."""
        return len(self.__pacientes_citados)

    def plazas_disponibles(self) -> int:
        """Devuelve las plazas libres según el cupo actual."""
        return max(0, self.citas_por_periodo - self.num_pacientes_citados())

    def tiene_paciente(self, id_paciente: str) -> bool:
        """Comprueba si el paciente tiene una cita pendiente en esta franja."""
        return id_paciente in self.__pacientes_citados

    @classmethod
    def asignar_citas_por_periodo(cls, n: int) -> None:
        """Establece el cupo común a partir de un entero positivo."""
        if type(n) is not int or n <= 0:
            raise ValueError("El cupo de citas debe ser un entero positivo.")
        cls.citas_por_periodo = n
