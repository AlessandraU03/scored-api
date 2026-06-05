from typing import Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from app.domain.entities.track import Track
from app.domain.ports.track_repository import ITrackRepository
from app.infrastructure.db.models import TrackModel
from app.infrastructure.db.mappers import to_track

class MySQLTrackRepository(ITrackRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, track: Track) -> Track:
        m = TrackModel(title_id=track.title_id, user_id=track.user_id,
                       song_name=track.song_name, artist=track.artist,
                       scene_description=track.scene_description, album=track.album,
                       spotify_id=track.spotify_id, cover_url=track.cover_url,
                       preview_url=track.preview_url, position=track.position)
        self.db.add(m); self.db.commit(); self.db.refresh(m)
        return to_track(m)

    def update(self, track: Track) -> Track:
        m = self.db.query(TrackModel).filter(TrackModel.id == track.id).first()
        m.scene_description = track.scene_description
        m.position = track.position; m.album = track.album
        m.updated_at = datetime.utcnow()
        self.db.commit(); self.db.refresh(m)
        return to_track(m)

    def delete(self, track_id: int) -> bool:
        m = self.db.query(TrackModel).filter(TrackModel.id == track_id).first()
        if not m: return False
        self.db.delete(m); self.db.commit()
        return True

    def find_by_id(self, track_id: int) -> Optional[Track]:
        m = self.db.query(TrackModel).filter(TrackModel.id == track_id).first()
        return to_track(m) if m else None

    def find_by_title(self, title_id: int) -> List[Track]:
        return [to_track(m) for m in self.db.query(TrackModel).filter(
            TrackModel.title_id == title_id).order_by(TrackModel.position).all()]

    def find_by_user(self, user_id: int) -> List[Track]:
        return [to_track(m) for m in self.db.query(TrackModel).filter(TrackModel.user_id == user_id).all()]
