"""Cinco ejercicios de desarrollo para el examen de laboratorio.

Resuelve cada ejercicio en su sección de este archivo. Son independientes.
Usa anotaciones de tipos, docstrings y las convenciones de nombres de las
prácticas. Descomenta los ejemplos de cada sección para comprobar tu solución.
El ejercicio 4 utiliza NumPy, como la práctica 3.
"""


# %% Ejercicio 1. Horario de un taller
#
# Un taller abre reservas en franjas consecutivas de 30 minutos. Implementa
# una clase HorarioTaller(inicio, fin) con las siguientes operaciones.
#
# - Expón inicio y fin como propiedades. inicio es de solo lectura y fin se
#   puede modificar. Tanto el constructor como el setter de fin deben exigir
#   que la duración sea un múltiplo positivo de 30 minutos, dentro del mismo
#   día. Valida el nuevo fin antes de guardarlo.
# - a_minutos(hora) es un método estático. Convierte una cadena en formato
#   estricto HH:MM a minutos desde medianoche. Acepta de "00:00" a "23:59".
# - desde_texto(texto) es un método de clase que crea un horario a partir de
#   una cadena en formato "HH:MM-HH:MM".
# - franjas() devuelve una lista de horas de inicio en formato HH:MM. El
#   extremo final queda excluido. Las franjas pueden empezar, por ejemplo, a
#   las 09:15 y 09:45.
# - Lanza ValueError ante un formato incorrecto o un horario inválido.
#
# Escribe aquí tu solución.

# Ejemplo de comprobación
# horario = HorarioTaller.desde_texto("09:15-10:45")
# assert HorarioTaller.a_minutos("09:15") == 555
# assert horario.inicio == "09:15"
# assert horario.franjas() == ["09:15", "09:45", "10:15"]
# horario.fin = "10:15"
# assert horario.franjas() == ["09:15", "09:45"]

# Casos adicionales
# Prueba que asignar "10:00" lanza ValueError y que fin conserva "10:15".
# Comprueba también que "9:15", "09:60" y "24:00" son horas inválidas.


# %% Ejercicio 2. Créditos de impresión
#
# La universidad cobra cada trabajo de impresión en créditos. Implementa
# una jerarquía que permita añadir nuevos tipos de impresión.
#
# - TrabajoImpresion(usuario, paginas) es una clase abstracta. Guarda sus
#   datos en atributos privados y expón usuario y paginas como propiedades
#   de solo lectura. Puedes asumir que usuario es una cadena no vacía.
#   Si paginas no es un entero positivo, lanza ValueError. Rechaza booleanos.
# - Define creditos() como método abstracto. Implementa __str__ en la clase
#   base con el formato "usuario (N créditos)", usando el resultado de
#   creditos() del objeto.
# - ImpresionBN(usuario, paginas) cobra 1 crédito por página.
# - ImpresionColor(usuario, paginas, alta_calidad=False) cobra 5 créditos por
#   página con alta calidad y 3 por página con calidad normal. Reutiliza el
#   constructor base.
# - creditos_por_usuario(trabajos) recibe una lista de trabajos y devuelve
#   un diccionario con el total de créditos por usuario. Usa creditos() de
#   forma polimórfica. Para una lista vacía, devuelve {}.
#
# Escribe aquí tu solución.

# Ejemplo de comprobación
# trabajos = [
#     ImpresionBN("ana", 4),
#     ImpresionColor("luis", 3),
#     ImpresionColor("ana", 2, alta_calidad=True),
# ]
# assert str(trabajos[0]) == "ana (4 créditos)"
# assert str(trabajos[2]) == "ana (10 créditos)"
# assert creditos_por_usuario(trabajos) == {"ana": 14, "luis": 9}
# assert creditos_por_usuario([]) == {}

# Casos adicionales
# Instanciar TrabajoImpresion con datos válidos debe lanzar TypeError.
# Comprueba que 0 páginas y el valor True para paginas provocan ValueError.


# %% Ejercicio 3. Cola de recogida de material
#
# Cada mostrador del laboratorio tiene su propia ColaRecogida(). En ella se
# guardan solicitudes pendientes en un diccionario con el código como clave
# y el nombre de quien recoge el material como valor. Puedes asumir que ambos
# datos son cadenas no vacías.
#
# - La cola empieza vacía. capacidad es un atributo de clase con valor
#   inicial 2. fijar_capacidad(n) es un método de clase que cambia el límite
#   de todas las colas, incluidas las ya creadas. Lanza ValueError si n no es
#   un entero positivo. Rechaza booleanos. Si el límite baja por debajo del
#   número de solicitudes pendientes, permite atenderlas todas y bloquea
#   nuevas solicitudes hasta que haya una plaza libre.
# - anadir(codigo, nombre) guarda la solicitud y devuelve None. Si el código
#   ya está en la cola, lanza ValueError. Para un código nuevo, lanza
#   ColaLlenaError si se ha alcanzado o superado la capacidad.
# - atender() retira la solicitud más antigua (orden de llegada) y devuelve
#   la tupla (codigo, nombre). Lanza ColaVaciaError si la cola está vacía.
# - cancelar(codigo) devuelve True si retira una solicitud pendiente, o
#   False si el código no está en la cola. len(cola) cuenta las pendientes.
#
# Escribe aquí tu solución.

# Ejemplo de comprobación
# cola_a, cola_b = ColaRecogida(), ColaRecogida()
# cola_a.anadir("R02", "Ana")
# cola_a.anadir("R01", "Luis")
# assert len(cola_a) == 2 and len(cola_b) == 0
# ColaRecogida.fijar_capacidad(1)
# assert len(cola_a) == 2
# assert cola_a.atender() == ("R02", "Ana")
# assert cola_a.cancelar("R99") is False
# assert cola_a.cancelar("R01") is True
# cola_b.anadir("R03", "Sara")
# ColaRecogida.fijar_capacidad(2)

# Casos adicionales
# Con capacidad 1 y R03 en cola_b, repetir R03 da ValueError y añadir R04
# da ColaLlenaError. Llamar a atender() con cola_a vacía da ColaVaciaError.


# %% Ejercicio 4. Ocupación de aulas y registro de consultas
#
# Un informe guarda cuántas personas han usado cada aula en cada franja.
# Implementa MatrizOcupacion(aulas, franjas). Cada fila representa un aula
# y cada columna una franja. Las dos listas contienen etiquetas de texto.
#
# - Guarda los recuentos en una matriz bidimensional de NumPy con tipo entero,
#   inicialmente llena de ceros. Conserva el orden de las etiquetas y copia
#   las listas que recibas. Lanza ValueError si un eje está vacío o contiene
#   etiquetas repetidas.
# - registrar(aula, franja, personas=1) suma personas a la celda indicada y
#   devuelve None. Lanza KeyError si falta alguna etiqueta y ValueError si
#   personas no es un entero positivo. Rechaza booleanos.
# - ocupacion_por_franja() devuelve un diccionario que asocia cada franja con
#   la suma de su columna. Incluye las franjas con total 0.
# - Sobrecarga + para devolver un informe nuevo con los recuentos sumados.
#   Lanza ValueError si las etiquetas de cualquiera de los ejes difieren
#   en contenido u orden. Al sumar, conserva los recuentos de ambos informes.
# - Define consultar(operacion, *args, **kwargs). Debe ejecutar la función
#   recibida con esos argumentos y devolver su resultado. Aplica a consultar
#   un decorador propio llamado registrar_consulta. Tras una llamada correcta
#   debe imprimir "NOMBRE -> RESULTADO" con el nombre de la función decorada
#   y devolver el mismo resultado. Si falla, deja que se propague la excepción.
#
# Escribe aquí tu solución.

# Ejemplo de comprobación
# aulas = ["A1", "A2"]
# franjas = ["09:00", "09:30", "10:00"]
# lunes = MatrizOcupacion(aulas, franjas)
# martes = MatrizOcupacion(aulas, franjas)
# lunes.registrar("A1", "09:00", 2)
# lunes.registrar("A2", "09:30", 4)
# lunes.registrar("A1", "09:30")
# martes.registrar("A2", "09:30", 2)
# suma = lunes + martes
# assert suma.ocupacion_por_franja() == {"09:00": 2, "09:30": 7, "10:00": 0}
# assert lunes.ocupacion_por_franja()["09:30"] == 5
# assert martes.ocupacion_por_franja()["09:30"] == 2
# total = consultar(lambda informe, hora: informe.ocupacion_por_franja()[hora],
#                   suma, hora="09:30")
# assert total == 7  # La consulta también imprime "consultar -> 7".

# Caso adicional
# Sumar informes con aulas ["A1", "A2"] y ["A2", "A1"] debe dar ValueError,
# aunque los dos tengan las mismas franjas.


# %% Ejercicio 5. Agenda de tutorías
#
# Cada estudiante tiene un tutor asignado y puede tener una única cita
# pendiente con él. Modela un CentroTutorias que agrupe las agendas de los
# tutores. Cada AgendaTutor(codigo, franjas, cupo=2) contiene una colección
# de objetos FranjaTutoria, uno por cada hora. Una franja guarda las citas
# pendientes en orden de reserva. Puedes asumir que el cupo es un entero
# positivo y que la lista contiene horas válidas y distintas en formato
# HH:MM, a las horas en punto o a las medias horas. Pueden llegar desordenadas.
# Usa cadenas como identificadores de estudiantes y tutores.
#
# Implementa estas operaciones públicas en CentroTutorias.
#
# - registrar_tutor(tutor) y alta_estudiante(id_estudiante, codigo_tutor)
#   devuelven None si el alta se completa. Lanza ValueError si se repite
#   un identificador en su registro o si el tutor indicado en el alta del
#   estudiante no existe.
# - reservar(id_estudiante, hora) devuelve True si añade una cita en la
#   agenda del tutor asignado. Devuelve False si el estudiante no está dado
#   de alta, ya tiene una cita pendiente, la franja no existe o está llena.
# - reprogramar(id_estudiante, nueva_hora) devuelve True si mueve la cita
#   al final de la cola de la nueva franja del mismo tutor. Devuelve False
#   si no hay cita, se indica la misma hora o el destino no está disponible.
#   Valida el destino antes de retirar la cita de su franja original.
# - atender(codigo_tutor) elige la primera franja con citas por orden de
#   hora y retira su reserva más antigua. Devuelve (hora, id_estudiante),
#   o None si la agenda está vacía. El estudiante puede volver a reservar.
# - estado(codigo_tutor) devuelve una lista de tuplas (hora, pendientes,
#   plazas_libres) con todas sus franjas, en orden cronológico. atender y
#   estado lanzan KeyError si el tutor no existe.
#
# Implementa main_tutorias() con datos iniciales de dos tutores y varios
# estudiantes. Ofrece opciones para reservar, reprogramar, atender,
# consultar el estado y salir. Si una opción o un código es incorrecto, muestra
# un mensaje y vuelve al menú. Concentra las entradas y salidas en esa función.
#
# Escribe aquí tu solución.

# Ejemplo de comprobación
# centro = CentroTutorias()
# centro.registrar_tutor(AgendaTutor("T1", ["10:00", "09:30"]))
# centro.registrar_tutor(AgendaTutor("T2", ["10:30"], cupo=1))
# for estudiante in ["E1", "E2", "E3"]:
#     centro.alta_estudiante(estudiante, "T1")
# centro.alta_estudiante("E4", "T2")
# assert centro.reservar("E2", "10:00") is True
# assert centro.reservar("E3", "09:30") is True
# assert centro.reservar("E1", "09:30") is True
# assert centro.reservar("E1", "10:00") is False
# assert centro.reservar("E4", "09:30") is False
# assert centro.reservar("E4", "10:30") is True
# assert centro.reprogramar("E2", "10:00") is False
# assert centro.reprogramar("E2", "09:30") is False
# assert centro.estado("T1") == [("09:30", 2, 0), ("10:00", 1, 1)]
# assert centro.atender("T1") == ("09:30", "E3")
# assert centro.reprogramar("E2", "09:30") is True
# assert centro.estado("T1") == [("09:30", 2, 0), ("10:00", 0, 2)]
# assert centro.atender("T1") == ("09:30", "E1")
# assert centro.atender("T1") == ("09:30", "E2")
# assert centro.atender("T1") is None
# assert centro.atender("T2") == ("10:30", "E4")
# assert centro.reservar("E3", "09:30") is True
