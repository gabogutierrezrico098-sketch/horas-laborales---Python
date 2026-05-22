# =================================================== # 
# CONTROL DE HORARIO SEMANAL - PARADIGMA ESTRUCTURADO
# =================================================== #

# --- Matriz de horarios --- #
# ESTRUCTURA: ["Nombre", "Lunes", "Martes", "Miercoles", "Jueves", "Viernes" ] #
equipo = [
    ["Juan", 8,8,8,8,8],
    ["Maria", 9,9,9,9,9],
    ["Pedro", 7,6,7,6,8],
    ["Ana", 8,7,6,5,8],
    ["Luis", 6,6,6,6,6]
]

UMBRAL_HORAS = 40   #Horas semanales para considerar sobrecarga
DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

# =======================================================#
#  Funcion para calcular horas totales por emepleado   
# =======================================================#
def calcular_horas_totales(equipo):
    horas_totales = []
    for empleado in equipo:
        nombre = empleado[0]
        horas = 0
        for i in range(1, len(empleado)):
            horas = horas + empleado[i]
        horas_totales.append((nombre, horas))
    return horas_totales

# ========================================================= #
# --- Funcion para identificar empleados con sobrecarga --- #
# ========================================================= #
def clasificar_jornada(nombre, horas, umbral):
    if horas > umbral:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estandar"
    return clasificacion

# ========================================================= #
# --- Funcion para mostrar resultados --- #
# ========================================================= #
def mostrar_resultados(horas_totales, umbral):
    print("=" * 42)
    print(" REPORTE DE HORAS SEMANALES")
    print("=" * 42)
    print(f" {'Nombre':<12} {'Total':>6} Jornada")
    print("-" * 42) 

    for nombre, horas in horas_totales:
        clasificacion = clasificar_jornada(nombre, horas, umbral)
        print(f" {nombre:<12} {horas:>5}h {clasificacion}")

    print("=" * 42)

# ========================================================= #
# --- Program principal --- #
# ========================================================= #
def main():
    horas_totales = calcular_horas_totales(equipo)
    mostrar_resultados(horas_totales, UMBRAL_HORAS)

if __name__ == "__main__":
    main()

