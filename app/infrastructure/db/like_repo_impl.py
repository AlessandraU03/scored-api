from typing import Optional
from sqlalchemy.orm import Session
from app.domain.entities.like import Like
from app.domain.ports.like_repository import ILikeRepository
from app.infrastructure.db.models import LikeModel
from app.infrastructure.db.mappers import to_like


class MySQLLikeRepository(ILikeRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, like: Like) -> Like:
        m = LikeModel(user_id=like.user_id, track_id=like.track_id)
        self.db.add(m); self.db.commit(); self.db.refresh(m)
        return to_like(m)

    def delete(self, user_id: int, track_id: int) -> bool:
        m = self.db.query(LikeModel).filter(
            LikeModel.user_id == user_id,
            LikeModel.track_id == track_id).first()
        if not m: return False
        self.db.delete(m); self.db.commit()
        return True

    def find(self, user_id: int, track_id: int) -> Optional[Like]:
        m = self.db.query(LikeModel).filter(
            LikeModel.user_id == user_id,
            LikeModel.track_id == track_id).first()
        return to_like(m) if m else None

    def count_by_track(self, track_id: int) -> int:
        return self.db.query(LikeModel).filter(LikeModel.track_id == track_id).count()

    def liked_by_user(self, user_id: int, track_id: int) -> bool:
        return self.find(user_id, track_id) is not None
