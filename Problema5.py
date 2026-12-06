
# Universidad Nacional Abierta y a Distancia - UNAD
# Programa: Ingenieria de Sistemas
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Estudiante: Farid Fierro de Sales
# Tutor: Fernando Rojas Rojas
# Problema 5: Clasificacion de la jornada laboral

# Matriz de trabajadores y horas diarias
trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 9, 9, 8, 9, 8],
    ["Andres", 7, 8, 7, 8, 7],
    ["Laura", 9, 10, 8, 9, 9]
]

# Funcion para calcular y clasificar la jornada laboral
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

# Presentacion de resultados
print("=" * 55)
print("INFORME DE HORAS SEMANALES")
print("=" * 55)

# Recorrido de la matriz
for trabajador in trabajadores:
    nombre = trabajador[0]
    horas = trabajador[1:]

    total, clasificacion = calcular_jornada(horas)

    print(f"Trabajador: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 55)

print("Proceso finalizado correctamente.")
