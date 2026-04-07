from enum import Enum

class EmotionalState(Enum):
    ENAMORADA = "Enamorada"
    ILUSIONADA = "Ilusionada"
    ALEGRE = "Alegre"
    NEUTRAL = "Neutral"
    TRISTE = "Triste"
    CANSADA = "Cansada"
    NECESITA_ATENCION = "Necesita atención"
    PREOCUPADA = "Preocupada"
    FRUSTRADA = "Frustrada"

def calcular_estado_emocional(g):
    if g.estres >= 60 and g.calidad < 20:
        return EmotionalState.FRUSTRADA
    if g.estres >= 40:
        return EmotionalState.PREOCUPADA
    if g.energia <= 30:
        return EmotionalState.CANSADA
    if g.chispa < 30 and g.calidad < 30:
        return EmotionalState.NECESITA_ATENCION
    if g.estres >= 30 and g.amor < 40:
        return EmotionalState.TRISTE
    if g.amor >= 80 and g.calidad >= 60 and g.chispa >= 30:
        return EmotionalState.ENAMORADA
    if g.chispa >= 70 or g.alegria >= 70:
        return EmotionalState.ILUSIONADA
    if g.alegria >= 50 and g.estres <= 40 and g.hambre <= 50:
        return EmotionalState.ALEGRE
    return EmotionalState.NEUTRAL