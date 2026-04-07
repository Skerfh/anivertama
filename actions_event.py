import random
from game_state import modificar_stat

TIPOS_CITA = ["Cena", "Cine", "Dibujar", "Scrollear"]

def aplicar_cita(g, tipo):
    # BASE COMÚN
    modificar_stat(g, "chispa", 10)
    modificar_stat(g, "calidad", 10)
    modificar_stat(g, "amor", 5)
    modificar_stat(g, "energia", -5)

    # EXTRAS POR TIPO
    if tipo == "Cena":
        modificar_stat(g, "hambre", -15)
        modificar_stat(g, "amor", 5)

    elif tipo == "Cine":
        modificar_stat(g, "alegria", 10)
        modificar_stat(g, "calidad", 5)

    elif tipo == "Dibujar":
        modificar_stat(g, "chispa", 10)
        modificar_stat(g, "alegria", 5)

    elif tipo == "Scrollear":
        modificar_stat(g, "energia", 7)
        modificar_stat(g, "estres", -5)

def resolver_evento_cita(g):
    tipo = random.choice(TIPOS_CITA)
    print(f"\n📅 Propuso una cita: {tipo}")
    print("1) Aceptar")
    print("2) Cambiar plan")
    print("3) Rechazar")
    op = input("> ")

    if op == "1":
        aplicar_cita(g, tipo)
        print(f"❤️ Disfrutaron una cita de {tipo}.")
    elif op == "2":
        tipo = elegir_tipo_cita(tipo)
        aplicar_cita(g, tipo)
        print(f"❤️ Cambiaron a {tipo} y lo pasaron muy bien.")
    else:
        print("😔 Rechazaste la cita.")
        modificar_stat(g, "amor", -5)
        modificar_stat(g, "estres", 5)

    g.cooldowns["planear_cita"] = 2
    g.recalcular_estado()

def resolver_evento_atencion(g):
    print("\n🥺 Necesita apoyo")
    print("1) Escuchar / acompañar")
    print("2) Ignorar")
    op = input("> ")

    if op == "1":
        modificar_stat(g, "estres", -20)
        modificar_stat(g, "calidad", 10)
        modificar_stat(g, "alegria", 5)
    else:
        modificar_stat(g, "estres", 5)
        modificar_stat(g, "alegria", -5)

    g.recalcular_estado()

def elegir_tipo_cita(excluir=None):
    opciones = [c for c in TIPOS_CITA if c != excluir]
    for i, c in enumerate(opciones, 1):
        print(f"{i}) {c}")
    return opciones[int(input("> ")) - 1]