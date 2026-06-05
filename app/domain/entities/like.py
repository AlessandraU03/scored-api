from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Like:
    """Like de un usuario a un soundtrack (track) de otro usuario."""
    user_id: int
    track_id: int
    id: Optional[int] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
