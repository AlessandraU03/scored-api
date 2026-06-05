from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Track:
    title_id: int
    user_id: int
    song_name: str
    artist: str
    scene_description: str
    id: Optional[int] = None
    album: Optional[str] = None
    spotify_id: Optional[str] = None
    cover_url: Optional[str] = None
    preview_url: Optional[str] = None
    position: int = 0
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def update(self, scene_description=None, position=None, album=None):
        if scene_description is not None: self.scene_description = scene_description
        if position is not None: self.position = position
        if album is not None: self.album = album
        self.updated_at = datetime.utcnow()
