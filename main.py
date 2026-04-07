import time
from game_state import GameState
from event_manager import EventManager
from events import aplicar_evento
from actions_event import resolver_evento_cita, resolver_evento_atencion
from actions_daily import mostrar_acciones_diarias, ejecutar_accion_diaria

DIA_SEGUNDOS = 5

g = GameState()
ev = EventManager()
dia = 1
ultimo = time.time()

print("❤️ Simulador de relación iniciado (Ctrl+C para salir)")

try:
    while True:
        ahora = time.time()
        if ahora - ultimo >= DIA_SEGUNDOS:
            ultimo = ahora
            print("\n" + "=" * 60)
            print(f"📆 Día {dia} | Estado: {g.estado_emocional.value}")
            print(
                f"❤️ Amor {g.amor} | 🤝 Calidad {g.calidad} | ✨ Chispa {g.chispa} | 😊 Alegría {g.alegria}\n"
                f"⚡ Energía {g.energia} | 🍽️ Hambre {g.hambre} | 😰 Estrés {g.estres}"
            )

            evento = ev.elegir_evento(g, dia)

            if evento == "cita":
                resolver_evento_cita(g)
            elif evento == "atencion":
                resolver_evento_atencion(g)
            else:
                aplicar_evento(evento, g)

            op = mostrar_acciones_diarias(g)
            if op != "0":
                ejecutar_accion_diaria(op, g)

            g.paso_del_tiempo()
            dia += 1

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\n👋 Juego terminado")