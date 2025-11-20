from sistema.facade import SistemaConsultorio
from sistema.strategy import OrdenarPorFecha, OrdenarPorPaciente, OrdenarPorTipo
from tabulate import tabulate


# -------------------------
# Función para imprimir tablas profesionales
# -------------------------
def imprimir_tabla(lista, titulo="Listado"):
    print(f"\n=== {titulo} ===")

    if not lista:
        print("No hay citas registradas.")
        return

    print(tabulate(
        lista,
        headers="keys",
        tablefmt="fancy_grid",
        showindex=True
    ))


# -------------------------
# DEMO DEL SISTEMA
# -------------------------
def demo():
    sistema = SistemaConsultorio()

    print(">>> Agendando citas de ejemplo...")

    # Agregar citas de prueba
    c1 = sistema.agendar_cita("general", "Ana Torres", "2025-06-02 12:00", doctor="Dra. López")
    c2 = sistema.agendar_cita("urgencia", "Juan Pérez", "2025-05-20 10:30")
    c3 = sistema.agendar_cita("especialidad", "María Ruiz", "2025-05-21 09:00", doctor="Dr. Gómez")
    c4 = sistema.agendar_cita("control", "Pedro Santos", "2025-05-22 11:00")

    # Listados ordenados
    imprimir_tabla(sistema.listar_citas(), "Listado sin ordenar")

    imprimir_tabla(
        sistema.listar_citas(strategy=OrdenarPorFecha()),
        "Listado ordenado por fecha"
    )

    imprimir_tabla(
        sistema.listar_citas(strategy=OrdenarPorPaciente()),
        "Listado ordenado por paciente"
    )

    imprimir_tabla(
        sistema.listar_citas(strategy=OrdenarPorTipo()),
        "Listado ordenado por tipo (urgencia primero)"
    )

    # Mostrar detalles
    print("\n=== Detalle de la primera cita creada ===")
    print(tabulate([c1], headers="keys", tablefmt="grid"))

    # Cancelar una cita
    print("\n>>> Cancelando la cita de Juan Pérez (urgencia)...")
    resultado = sistema.cancelar_cita(c2["id"])
    print("Cancelada:", resultado)

    # Listado final
    imprimir_tabla(
        sistema.listar_citas(strategy=OrdenarPorFecha()),
        "Listado final ordenado por fecha"
    )


if __name__ == "__main__":
    demo()
