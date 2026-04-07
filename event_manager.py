import random

EVENT_COOLDOWNS = {
    "sorpresa": 4,
    "cita": 3,
    "negativo": 5,
    "atencion": 3
}

class EventManager:
    def __init__(self):
        self.cooldowns = {}

    def puede(self, evento, dia):
        return self.cooldowns.get(evento, 0) <= dia

    def activar(self, evento, dia):
        self.cooldowns[evento] = dia + EVENT_COOLDOWNS[evento]

    def elegir_evento(self, g, dia):
        eventos = [("neutral", 40)]

        if g.amor >= 40 and self.puede("sorpresa", dia):
            eventos.append(("sorpresa", 20))
        if g.calidad < 60 and self.puede("cita", dia):
            eventos.append(("cita", 15))
        if g.estres > 40 and self.puede("negativo", dia):
            eventos.append(("negativo", 10))
        if g.chispa < 30 and g.calidad < 30 and self.puede("atencion", dia):
            eventos.append(("atencion", 15))

        total = sum(p for _, p in eventos)
        r = random.uniform(0, total)
        acc = 0

        for e, p in eventos:
            acc += p
            if r <= acc:
                if e != "neutral":
                    self.activar(e, dia)
                return e
        return "neutral"