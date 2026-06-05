from enum import Enum

class TitleType(str, Enum):
    PELICULA   = "pelicula"
    SERIE      = "serie"
    ANIME      = "anime"
    DOCUMENTAL = "documental"
    CORTO      = "corto"
