"""Tipos de pacientes del ambulatorio."""

from abc import ABC, abstractmethod


class Paciente(ABC):
    """Base común para los pacientes adultos e infantiles."""

    def __init__(self, identif: str) -> None:
        """Guarda el identificador del paciente."""
        self.__identif: str = identif

    @property
    def identif(self) -> str:
        """Devuelve el identificador del paciente."""
        return self.__identif

    @abstractmethod
    def tipo(self) -> str:
        """Describe el tipo de paciente."""


class Adulto(Paciente):
    """Paciente adulto con información sobre su actividad laboral."""

    def __init__(self, identif: str, en_activo: bool) -> None:
        """Inicializa el identificador y la situación laboral."""
        super().__init__(identif)
        self.__en_activo: bool = en_activo

    def tipo(self) -> str:
        """Indica que el paciente es adulto."""
        return "Es adulto"

    def esta_activo(self) -> bool:
        """Indica si el paciente está en activo."""
        return self.__en_activo


class Infantil(Paciente):
    """Paciente infantil con información sobre su edad y sexo."""

    def __init__(self, identif: str, edad: int, sexo: str) -> None:
        """Inicializa los datos de un paciente con edad igual o mayor que cero."""
        if type(edad) is not int or edad < 0:
            raise ValueError("La edad debe ser un entero mayor o igual que cero.")
        super().__init__(identif)
        self.__edad: int = edad
        self.__sexo: str = sexo

    def tipo(self) -> str:
        """Indica que el paciente es infantil."""
        return "Es infantil"

    def es_varon(self) -> bool:
        """Indica si el sexo registrado es masculino."""
        return self.__sexo.strip().casefold() == "masculino"
