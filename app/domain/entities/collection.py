from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Collection:
    user_id: int
    name: str
    id: Optional[int] = None
    description: Optional[str] = None
    cover_color: str = "#1a1a2e"
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def update(self, name=None, description=None, cover_color=None):
        if name is not None: self.name = name
        if description is not None: self.description = description
        if cover_color is not None: self.cover_color = cover_color
        self.updated_at = datetime.utcnow()
