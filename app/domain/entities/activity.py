from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Activity:
    """
    Entrada del feed global de actividad.
    Se crea automáticamente cuando alguien agrega un título o un track.
    """
    user_id: int
    action_type: str    # "added_title" | "added_track"
    title_id: int
    id: Optional[int] = None
    track_id: Optional[int] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
