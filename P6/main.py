"""Menú de consola para gestionar las consultas del ambulatorio."""

from ambulatorio import Ambulatorio
from medico import Medico
from paciente import Adulto, Infantil, Paciente


def _leer_cadena(mensaje: str) -> str:
    """Lee una cadena no vacía y elimina los espacios exteriores."""
    valor = input(mensaje).strip()
    if not valor:
        raise ValueError("Introduce un valor.")
    return valor


def _leer_entero(mensaje: str) -> int:
    """Lee un entero y muestra un error de entrada en español."""
    try:
        return int(input(mensaje))
    except ValueError:
        raise ValueError("Introduce un número entero.") from None


def _elegir_opcion(opciones: list[str]) -> int:
    """Muestra las opciones y devuelve la posición elegida desde cero."""
    for numero, opcion in enumerate(opciones, start=1):
        print(f"{numero}. {opcion}")
    numero = _leer_entero("Selecciona una opción: ")
    if not 1 <= numero <= len(opciones):
        raise ValueError(f"Elige una opción entre 1 y {len(opciones)}.")
    return numero - 1


def _elegir_medico(centro: Ambulatorio) -> Medico:
    """Pide que se seleccione uno de los médicos del ambulatorio."""
    if centro.num_medicos() == 0:
        raise ValueError("Primero debes dar de alta un médico.")
    medicos = [centro.obtener_medico(i) for i in range(centro.num_medicos())]
    print("Médicos del ambulatorio")
    indice = _elegir_opcion([
        f"{medico.nombre} ({medico.identif}), {medico.horario}" for medico in medicos
    ])
    return medicos[indice]


def _alta_medico(centro: Ambulatorio) -> None:
    """Lee los datos del médico y lo da de alta en el ambulatorio."""
    identif = _leer_cadena("Identificador del médico: ")
    nombre = _leer_cadena("Nombre del médico: ")
    horario = _leer_cadena("Horario de consulta (hh:mm-hh:mm): ")
    centro.anadir_medico(Medico(identif, nombre, horario))
    print(f"{nombre} ha sido dado de alta.")


def _alta_paciente(centro: Ambulatorio) -> None:
    """Crea un paciente adulto o infantil y lo inscribe con un médico."""
    medico = _elegir_medico(centro)
    identif = _leer_cadena("Identificador del paciente: ")
    print("Tipo de paciente")
    tipo = _elegir_opcion(["Adulto", "Infantil"])
    paciente: Paciente
    if tipo == 0:
        print("Situación laboral")
        en_activo = _elegir_opcion(["En activo", "Inactivo"]) == 0
        paciente = Adulto(identif, en_activo)
    else:
        edad = _leer_entero("Edad: ")
        sexo = _leer_cadena("Sexo: ")
        paciente = Infantil(identif, edad, sexo)
    centro.anadir_paciente(paciente, medico)
    print(f"Paciente {identif} dado de alta con {medico.nombre}.")


def _solicitar_cita(centro: Ambulatorio) -> None:
    """Ofrece las franjas disponibles del médico asignado y registra la elección."""
    identif = _leer_cadena("Identificador del paciente: ")
    medico = centro.medico_de_paciente(identif)
    if medico is None:
        raise ValueError(f"El paciente {identif} no está dado de alta.")

    horas = medico.periodos_disponibles(identif)
    if not horas:
        print(f"No quedan franjas disponibles para este paciente con {medico.nombre}.")
        return

    print(f"Franjas disponibles con {medico.nombre}")
    hora = horas[_elegir_opcion(horas)]
    if medico.anadir_cita_paciente(hora, identif):
        print(f"Cita de {identif} confirmada a las {hora} con {medico.nombre}.")
    else:
        print("No se pudo reservar la franja seleccionada.")


def _consultar_estado(centro: Ambulatorio) -> None:
    """Muestra el total de citas del día y la ocupación de cada consulta."""
    medicos = [centro.obtener_medico(i) for i in range(centro.num_medicos())]
    total = sum(medico.total_pacientes_citados() for medico in medicos)
    print(f"Total de citas pendientes del día en el ambulatorio: {total}")
    if not medicos:
        print("Todavía no hay médicos dados de alta.")
    for medico in medicos:
        print(f"\n{medico.nombre} ({medico.identif}), {medico.horario}")
        print(
            f"Pacientes asignados: {medico.num_pacientes()} | "
            f"Citas pendientes: {medico.total_pacientes_citados()}"
        )
        for hora, pendientes, libres in medico.estado_consulta():
            print(f"  {hora} | Citas pendientes: {pendientes} | Plazas libres: {libres}")


def main() -> None:
    """Ejecuta el menú del ambulatorio hasta que el usuario sale."""
    centro = Ambulatorio("Ambulatorio")
    opciones = [
        "Dar de alta un médico",
        "Dar de alta un paciente",
        "Solicitar una cita",
        "Atender la siguiente cita",
        "Consultar el estado de las consultas",
        "Salir",
    ]
    print(centro.nombre)
    while True:
        print()
        try:
            opcion = _elegir_opcion(opciones)
            if opcion == 0:
                _alta_medico(centro)
            elif opcion == 1:
                _alta_paciente(centro)
            elif opcion == 2:
                _solicitar_cita(centro)
            elif opcion == 3:
                print(_elegir_medico(centro).siguiente_cita())
            elif opcion == 4:
                _consultar_estado(centro)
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
