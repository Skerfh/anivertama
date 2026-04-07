from emotional_state import calcular_estado_emocional

def clamp(v, mn=0, mx=100):
    return max(mn, min(mx, v))

def modificar_stat(g, stat, delta):
    setattr(g, stat, clamp(getattr(g, stat) + delta))

class GameState:
    def __init__(self):
        self.amor = 50
        self.calidad = 40
        self.chispa = 50
        self.alegria = 50
        self.energia = 80
        self.hambre = 20
        self.estres = 20

        self.comio_hoy = False

        self.cooldowns = {
            "detalle": 0,
            "planear_cita": 0
        }

        self.estado_emocional = calcular_estado_emocional(self)

    def recalcular_estado(self):
        self.estado_emocional = calcular_estado_emocional(self)

    def paso_del_tiempo(self):
        modificar_stat(self, "energia", -2)

        if not self.comio_hoy:
            modificar_stat(self, "hambre", 5)

        modificar_stat(self, "chispa", -6)
        modificar_stat(self, "calidad", -4)
        modificar_stat(self, "estres", -2)
        modificar_stat(self, "alegria", -3)

        self.comio_hoy = False

        for k in self.cooldowns:
            self.cooldowns[k] = max(0, self.cooldowns[k] - 1)

        self.recalcular_estado()