"""Centro de salud y asignación de pacientes a sus médicos."""

from medico import Medico
from paciente import Paciente


class Ambulatorio:
    """Agrupa los médicos que atienden en el centro de salud."""

    def __init__(self, nombre: str) -> None:
        """Inicializa un centro con su lista de médicos vacía."""
        self.__nombre: str = nombre
        self.__medico: list[Medico] = []

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del ambulatorio."""
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str) -> None:
        """Actualiza el nombre del ambulatorio."""
        self.__nombre = nombre

    def anadir_medico(self, medico: Medico) -> None:
        """Da de alta un médico con un identificador libre en el ambulatorio."""
        if any(registrado.identif == medico.identif for registrado in self.__medico):
            raise ValueError(f"Ya existe un médico con el identificador {medico.identif}.")
        self.__medico.append(medico)

    def obtener_medico(self, i: int) -> Medico:
        """Devuelve el médico de la posición indicada en la lista de altas."""
        return self.__medico[i]

    def num_medicos(self) -> int:
        """Devuelve el número de médicos del ambulatorio."""
        return len(self.__medico)

    def anadir_paciente(self, paciente: Paciente, medico: Medico) -> None:
        """Da de alta un paciente y lo asigna a un médico del ambulatorio."""
        if medico not in self.__medico:
            raise ValueError("El médico debe estar dado de alta en el ambulatorio.")
        if self.medico_de_paciente(paciente.identif) is not None:
            raise ValueError(f"El paciente {paciente.identif} ya está dado de alta.")
        medico.anadir_paciente(paciente)

    def medico_de_paciente(self, id_paciente: str) -> Medico | None:
        """Devuelve el médico asignado si el paciente figura en el ambulatorio."""
        for medico in self.__medico:
            if medico.obtener_paciente(id_paciente) is not None:
                return medico
        return None
