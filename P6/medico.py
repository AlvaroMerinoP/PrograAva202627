"""Médico del ambulatorio y su agenda diaria."""

import re
from typing import ClassVar

from citas import Citas, PeriodoCompletoError
from paciente import Paciente


class Medico:
    """Mantiene los pacientes asignados y las citas pendientes del día."""

    __hora_periodo: ClassVar[list[str]] = [
        f"{hora:02d}:{minuto:02d}" for hora in range(24) for minuto in (0, 30)
    ]

    def __init__(self, identif: str, nombre: str, horario: str) -> None:
        """Crea la agenda y prepara las franjas a partir del horario de consulta."""
        self.__identif: str = identif
        self.__nombre: str = nombre
        self.__horario: str
        self.__pacientes: dict[str, Paciente] = {}
        self.__periodos: list[Citas] = []
        self.horario = horario

    @property
    def identif(self) -> str:
        """Devuelve el identificador del médico."""
        return self.__identif

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del médico."""
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str) -> None:
        """Actualiza el nombre del médico."""
        self.__nombre = nombre

    @property
    def horario(self) -> str:
        """Devuelve el horario con formato hh:mm-hh:mm."""
        return self.__horario

    @horario.setter
    def horario(self, horario: str) -> None:
        """Actualiza las franjas de consulta conservando las citas pendientes."""
        horas = self._horas_del_horario(horario)
        periodos_actuales = {periodo.hora: periodo for periodo in self.__periodos}
        for hora, periodo in periodos_actuales.items():
            if hora not in horas and periodo.num_pacientes_citados():
                raise ValueError(f"Hay citas pendientes a las {hora} fuera del nuevo horario.")

        self.__periodos = [
            periodos_actuales[hora] if hora in periodos_actuales else Citas(hora)
            for hora in horas
        ]
        self.__horario = horario

    @classmethod
    def _horas_del_horario(cls, horario: str) -> list[str]:
        """Calcula las horas de inicio de los periodos completos de 30 minutos."""
        partes = re.fullmatch(
            r"([0-9]{2}):([0-9]{2})-([0-9]{2}):([0-9]{2})", horario
        )
        if partes is None:
            raise ValueError("El horario debe tener el formato hh:mm-hh:mm.")

        hora_inicio, minuto_inicio, hora_fin, minuto_fin = map(int, partes.groups())
        inicio = hora_inicio * 60 + minuto_inicio
        fin = hora_fin * 60 + minuto_fin
        duracion = fin - inicio
        if (
            minuto_inicio >= 60
            or minuto_fin >= 60
            or fin > 24 * 60
            or duracion <= 0
            or duracion % 30 != 0
        ):
            raise ValueError(
                "El horario debe contener periodos completos de 30 minutos dentro del día."
            )

        primer_periodo, desfase = divmod(inicio, 30)
        ultimo_periodo = primer_periodo + duracion // 30
        return [
            f"{hora[:3]}{int(hora[3:]) + desfase:02d}"
            for hora in cls.__hora_periodo[primer_periodo:ultimo_periodo]
        ]

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Asigna al médico un paciente con un identificador todavía libre."""
        if paciente.identif in self.__pacientes:
            raise ValueError(f"El paciente {paciente.identif} ya está asignado a este médico.")
        self.__pacientes[paciente.identif] = paciente

    def obtener_paciente(self, id_paciente: str) -> Paciente | None:
        """Busca el paciente entre los asignados a este médico."""
        return self.__pacientes.get(id_paciente)

    def anadir_cita_paciente(self, hora: str, id_paciente: str) -> bool:
        """Intenta reservar una plaza para un paciente asignado al médico."""
        paciente = self.obtener_paciente(id_paciente)
        if paciente is None:
            return False

        periodo = next((periodo for periodo in self.__periodos if periodo.hora == hora), None)
        if periodo is None:
            return False

        try:
            periodo.anadir_paciente(paciente)
        except (PeriodoCompletoError, ValueError):
            return False
        return True

    def siguiente_cita(self) -> str:
        """Atiende la primera cita pendiente por hora y orden de solicitud."""
        for periodo in self.__periodos:
            if periodo.num_pacientes_citados():
                paciente = periodo.siguiente_paciente()
                return f"{periodo.hora} - Paciente {paciente.identif}. {paciente.tipo()}."
        return "No existen más citas pendientes para este médico."

    def num_periodos(self) -> int:
        """Devuelve el número de periodos diarios de la consulta."""
        return len(self.__periodos)

    def num_pacientes(self) -> int:
        """Devuelve el número de pacientes asignados al médico."""
        return len(self.__pacientes)

    def total_pacientes_citados(self) -> int:
        """Cuenta las citas pendientes del médico en todos sus periodos."""
        return sum(periodo.num_pacientes_citados() for periodo in self.__periodos)

    def periodos_disponibles(self, id_paciente: str) -> list[str]:
        """Devuelve las horas que puede reservar el paciente indicado."""
        if self.obtener_paciente(id_paciente) is None:
            return []
        return [
            periodo.hora for periodo in self.__periodos
            if periodo.plazas_disponibles() > 0 and not periodo.tiene_paciente(id_paciente)
        ]

    def estado_consulta(self) -> list[tuple[str, int, int]]:
        """Devuelve la hora, las citas pendientes y las plazas libres de cada franja."""
        return [
            (periodo.hora, periodo.num_pacientes_citados(), periodo.plazas_disponibles())
            for periodo in self.__periodos
        ]
