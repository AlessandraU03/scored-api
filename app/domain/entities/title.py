from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from app.domain.value_objects.mood import Mood


@dataclass
class Title:
    """
    Entidad Title rediseñada.
    Ya NO guarda nombre, poster, director ni año — esos vienen de TMDB.
    Solo guarda lo que el usuario aporta: nota, mood, puntuación.
    """
    user_id: int
    tmdb_id: int          # ID de la película/serie en TMDB
    tmdb_type: str        # "movie" o "tv"
    id: Optional[int] = None
    personal_note: Optional[str] = None
    mood: Optional[Mood] = None
    score: Optional[float] = None   # 0.5 a 5.0 (estrellas con mitades)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def update(self, personal_note=None, mood=None, score=None):
        if personal_note is not None: self.personal_note = personal_note
        if mood is not None:          self.mood = mood
        if score is not None:         self.score = score
        self.updated_at = datetime.utcnow()
