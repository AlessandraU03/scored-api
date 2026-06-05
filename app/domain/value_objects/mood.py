from enum import Enum

class Mood(str, Enum):
    EUFORIA     = "euforia"
    NOSTALGIA   = "nostalgia"
    TRISTEZA    = "tristeza"
    REFLEXION   = "reflexion"
    ADRENALINA  = "adrenalina"
    CALMA       = "calma"
    CONFUSION   = "confusion"
    INSPIRACION = "inspiracion"
