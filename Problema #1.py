# Evaluación Final POA - Fase 5: Nivel de compromiso en sesiones de clientes
# Grupo: 213022_1007

UMBRAL_DURACION_ALTO = 180
UMBRAL_CLICS_ALTO = 8
UMBRAL_DURACION_BAJO = 60
UMBRAL_CLICS_BAJO = 3

# Matriz: [ID del Cliente, Duración de la sesión (en segundos), Número de clics]
sesiones = [
    ["CLI-001", 240, 12],  # Alto (duración > 180 y clics > 8)
    ["CLI-002", 45, 2],    # Bajo (duración < 60 o clics < 3)
    ["CLI-003", 120, 6],   # Medio (otros casos)
    ["CLI-004", 210, 2],   # Bajo (clics < 3)
    ["CLI-005", 195, 9],   # Alto (duración > 180 y clics > 8)
    ["CLI-006", 75, 10],   # Medio (duración no supera 180)
]


def clasificar_compromiso(duracion_seg, num_clics):
    """Clasifica el nivel de compromiso de una sesión según duración y clics."""
    if duracion_seg > UMBRAL_DURACION_ALTO and num_clics > UMBRAL_CLICS_ALTO:
        return "Alto"
    elif duracion_seg < UMBRAL_DURACION_BAJO or num_clics < UMBRAL_CLICS_BAJO:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones):
    """Recorre la matriz de sesiones y muestra el informe de compromiso."""
    print("=== INFORME DE COMPROMISO POR SESIÓN (GRUPO 213022_1007) ===")
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"Cliente: {id_cliente} | Duración: {duracion}s | Clics: {clics} | Compromiso: {nivel}")


if __name__ == "__main__":
    generar_informe_sesiones(sesiones)
