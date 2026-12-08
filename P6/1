"""Batería de pruebas incluida en el enunciado de la práctica 6."""

from ambulatorio import Ambulatorio
from citas import Citas, PeriodoCompletoError, SinPacientesError
from medico import Medico
from paciente import Adulto, Infantil


def ejecutar_pruebas() -> None:
    """Ejecuta una batería de pruebas verificando las clases y métodos."""
    print("=== INICIANDO PRUEBAS DE LA PRÁCTICA 6 ===")

    # 1. Pruebas de la jerarquía de Pacientes
    adulto_activo = Adulto(identif="11111111A", en_activo=True)
    adulto_inactivo = Adulto(identif="22222222B", en_activo=False)
    infante_nino = Infantil(identif="33333333C", edad=8, sexo="masculino")
    infante_nina = Infantil(identif="44444444D", edad=5, sexo="femenino")

    assert adulto_activo.tipo() == "Es adulto"
    assert adulto_activo.esta_activo() is True
    assert adulto_inactivo.esta_activo() is False
    assert infante_nino.tipo() == "Es infantil"
    assert infante_nino.es_varon() is True
    assert infante_nina.es_varon() is False
    print("✓ Clases Paciente, Adulto e Infantil verificadas correctamente.")

    # 2. Pruebas de Citas y control de excepciones
    Citas.asignar_citas_por_periodo(2)  # Configurar capacidad a 2 para probar el límite
    cita_0900 = Citas("09:00")
    assert cita_0900.hora == "09:00"
    assert cita_0900.num_pacientes_citados() == 0

    cita_0900.anadir_paciente(adulto_activo)
    cita_0900.anadir_paciente(infante_nino)
    assert cita_0900.num_pacientes_citados() == 2

    # Verificar PeriodoCompletoError
    try:
        cita_0900.anadir_paciente(infante_nina)
        assert False, "Debería haber lanzado PeriodoCompletoError"
    except PeriodoCompletoError:
        print("✓ Excepción PeriodoCompletoError capturada y verificada.")

    # Verificar atención FIFO
    atendido1 = cita_0900.siguiente_paciente()
    assert atendido1.identif == "11111111A"
    assert cita_0900.num_pacientes_citados() == 1

    atendido2 = cita_0900.siguiente_paciente()
    assert atendido2.identif == "33333333C"
    assert cita_0900.num_pacientes_citados() == 0

    # Verificar SinPacientesError
    try:
        cita_0900.siguiente_paciente()
        assert False, "Debería haber lanzado SinPacientesError"
    except SinPacientesError:
        print("✓ Excepción SinPacientesError capturada y verificada.")

    # 3. Pruebas de Ambulatorio y Medico
    centro = Ambulatorio("Centro de Salud La Alamedilla")
    assert centro.nombre == "Centro de Salud La Alamedilla"

    dr_perez = Medico("MED001", "Dr. Pérez", "09:00-15:00")
    dr_gomez = Medico("MED002", "Dra. Gómez", "15:00-21:00")

    centro.anadir_medico(dr_perez)
    centro.anadir_medico(dr_gomez)
    assert centro.num_medicos() == 2
    assert centro.obtener_medico(0).identif == "MED001"
    assert centro.obtener_medico(1).nombre == "Dra. Gómez"
    print("✓ Clase Ambulatorio y adición de médicos verificada.")

    # 4. Asignación de pacientes al médico
    dr_perez.anadir_paciente(adulto_activo)
    dr_perez.anadir_paciente(infante_nino)
    assert dr_perez.num_pacientes() == 2
    assert dr_perez.obtener_paciente("11111111A") is not None
    assert dr_perez.obtener_paciente("99999999Z") is None
    print("✓ Asignación y consulta de pacientes del médico verificada.")

    # 5. Citaciones con el médico
    # Paciente no dado de alta -> debe fallar (False)
    assert dr_perez.anadir_cita_paciente("09:00", "44444444D") is False

    # Pacientes dados de alta
    assert dr_perez.anadir_cita_paciente("09:00", "11111111A") is True
    assert dr_perez.anadir_cita_paciente("09:00", "33333333C") is True

    # Periodo completo (límite establecido en 2) -> debe fallar (False)
    paciente_extra = Adulto("55555555E", en_activo=True)
    dr_perez.anadir_paciente(paciente_extra)
    assert dr_perez.anadir_cita_paciente("09:00", "55555555E") is False

    # Citarlo a las 09:30 sí debe funcionar
    assert dr_perez.anadir_cita_paciente("09:30", "55555555E") is True

    assert dr_perez.total_pacientes_citados() == 3
    print("✓ Adición de citas y control de cupo en Medico verificados.")

    # 6. Flujo de atención de citas (cronológico y FIFO)
    msg1 = dr_perez.siguiente_cita()
    assert "11111111A" in msg1
    print(f"  -> {msg1}")

    msg2 = dr_perez.siguiente_cita()
    assert "33333333C" in msg2
    print(f"  -> {msg2}")

    msg3 = dr_perez.siguiente_cita()
    assert "55555555E" in msg3 and "09:30" in msg3
    print(f"  -> {msg3}")

    msg_fin = dr_perez.siguiente_cita()
    assert msg_fin == "No existen más citas pendientes para este médico."
    print(f"  -> {msg_fin}")
    assert dr_perez.total_pacientes_citados() == 0
    print("✓ Orden de atención cronológica y vaciado de citas verificado.")

    print("\n=== ¡TODAS LAS PRUEBAS SE SUPERARON EXITOSAMENTE! ===")


if __name__ == "__main__":
    ejecutar_pruebas()
