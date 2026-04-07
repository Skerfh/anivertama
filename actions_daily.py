from game_state import modificar_stat
from actions_event import aplicar_cita, elegir_tipo_cita

def mostrar_acciones_diarias(g):
    print("\n🎮 Acciones diarias:")
    if g.cooldowns["detalle"] == 0:
        print("1) Dar detalle")
    print("2) Comer")
    print("3) Escuchar música")
    print("4) Bañarse")
    print("5) Dormir 😴")
    if g.cooldowns["planear_cita"] == 0:
        print("6) Planear cita")
    print("7) Minijuego")
    print("0) Nada")
    return input("> ")

def ejecutar_accion_diaria(op, g):
    if op == "1" and g.cooldowns["detalle"] == 0:
        dar_detalle(g)
    elif op == "2":
        comer(g)
    elif op == "3":
        modificar_stat(g, "estres", -5)
        modificar_stat(g, "energia", 7)
        modificar_stat(g, "alegria", 3)
        print("🎧 Escucharon música.")
    elif op == "4":
        modificar_stat(g, "calidad", 5)
        modificar_stat(g, "amor", 5)
        modificar_stat(g, "energia", 5)
        print("🚿 Se bañaron.")
    elif op == "5":
        modificar_stat(g, "energia", 10)
        modificar_stat(g, "estres", -5)
        print("😴 Dormiste bien.")
    elif op == "6" and g.cooldowns["planear_cita"] == 0:
        tipo = elegir_tipo_cita()
        aplicar_cita(g, tipo)
        print(f"❤️ Planearon una cita de {tipo}.")
        g.cooldowns["planear_cita"] = 2
    elif op == "7":
        modificar_stat(g, "alegria", 10)
        print("🎮 Jugaron un minijuego.")

    g.recalcular_estado()

def dar_detalle(g):
    detalles = {
        "Flores": {"alegria": 5},
        "Moro del Ástor": {"hambre": -10, "alegria": 5},
        "Obleas": {"hambre": -15},
        "Peluche": {"amor": 5, "alegria": 5},
        "Carta": {"chispa": 10}
    }

    print("\n🎁 Elige un detalle:")
    opciones = list(detalles)
    for i, d in enumerate(opciones, 1):
        print(f"{i}) {d}")

    elegido = opciones[int(input("> ")) - 1]
    modificar_stat(g, "chispa", 15)
    modificar_stat(g, "alegria", 10)

    for stat, delta in detalles[elegido].items():
        modificar_stat(g, stat, delta)

    g.cooldowns["detalle"] = 3
    print(f"🎁 Diste: {elegido}")

def comer(g):
    comidas = {
        "Snack": {"hambre": -5},
        "Comida normal": {"hambre": -15},
        "Especial": {"hambre": -20, "energia": 4, "alegria": 5}
    }

    print("\n🍽️ ¿Qué quieres comer?")
    opciones = list(comidas)
    for i, c in enumerate(opciones, 1):
        print(f"{i}) {c}")

    elegido = opciones[int(input("> ")) - 1]
    for stat, delta in comidas[elegido].items():
        modificar_stat(g, stat, delta)

    g.comio_hoy = True
    print(f"😋 Comiste {elegido}.")