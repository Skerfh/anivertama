from game_state import modificar_stat

def aplicar_evento(evento, g):
    print(f"\n📢 Evento: {evento.upper()}")

    if evento == "neutral":
        print("😌 Día tranquilo.")
    elif evento == "sorpresa":
        print("💐 Recibiste una sorpresa.")
        modificar_stat(g, "chispa", 20)
        modificar_stat(g, "alegria", 10)
        modificar_stat(g, "amor", 5)
        modificar_stat(g, "estres", -10)
        g.cooldowns["detalle"] = 3
    elif evento == "negativo":
        print("💼 Día difícil en el trabajo.")
        modificar_stat(g, "estres", 20)
        modificar_stat(g, "energia", -5)

    g.recalcular_estado()