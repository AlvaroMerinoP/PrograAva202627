# Práctica 6

Desde `P6`, usa Python 3.10 o posterior para abrir el menú del ambulatorio y ejecutar las pruebas del enunciado. [Enunciado](Practica6.pdf)

```sh
python3 main.py
python3 pruebas.py
```

El menú permite dar de alta médicos y pacientes, reservar una franja con el médico asignado, atender la siguiente cita y consultar el total de citas pendientes y las plazas libres por franja. Los datos se guardan en memoria durante la ejecución.

Cada horario abarca periodos completos de 30 minutos dentro del día. El cupo inicial es de cinco pacientes por periodo y se puede cambiar con `Citas.asignar_citas_por_periodo(n)`. Si se modifica el horario de un médico, las franjas que se mantienen conservan sus citas. El cambio se rechaza si elimina alguna franja con citas pendientes.

## Diagrama de clases UML

```mermaid
classDiagram
    class Ambulatorio {
        -str __nombre
        -list~Medico~ __medico
        +str nombre
        +anadir_medico(medico)
        +obtener_medico(i) Medico
        +num_medicos() int
        +anadir_paciente(paciente, medico)
        +medico_de_paciente(id_paciente) Medico?
    }
    class Medico {
        -str __identif
        -str __nombre
        -str __horario
        -dict __pacientes
        -list~Citas~ __periodos
        -list~str~ __hora_periodo$
        +str identif
        +str nombre
        +str horario
        +anadir_paciente(paciente)
        +obtener_paciente(id_paciente) Paciente?
        +anadir_cita_paciente(hora, id_paciente) bool
        +siguiente_cita() str
        +num_periodos() int
        +num_pacientes() int
        +total_pacientes_citados() int
        +periodos_disponibles(id_paciente) list~str~
        +estado_consulta() list~tuple~
    }
    class Citas {
        -str __hora
        -dict __pacientes_citados
        +int citas_por_periodo$
        +str hora
        +anadir_paciente(paciente)
        +siguiente_paciente() Paciente
        +num_pacientes_citados() int
        +plazas_disponibles() int
        +tiene_paciente(id_paciente) bool
        +asignar_citas_por_periodo(n)$
    }
    class Paciente {
        <<abstract>>
        -str __identif
        +str identif
        +tipo() str*
    }
    class Adulto {
        -bool __en_activo
        +tipo() str
        +esta_activo() bool
    }
    class Infantil {
        -int __edad
        -str __sexo
        +tipo() str
        +es_varon() bool
    }
    class PeriodoCompletoError {
        <<exception>>
    }
    class SinPacientesError {
        <<exception>>
    }
    Ambulatorio "0..1" o-- "0..*" Medico : agrupa
    Medico "1" *-- "1..*" Citas : organiza
    Medico "0..1" --> "0..*" Paciente : tiene asignados
    Citas "0..*" --> "0..*" Paciente : cita
    Paciente <|-- Adulto
    Paciente <|-- Infantil
    Citas ..> PeriodoCompletoError : lanza
    Citas ..> SinPacientesError : lanza
```
