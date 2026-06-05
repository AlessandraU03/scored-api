from typing import Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from app.domain.entities.title import Title
from app.domain.ports.title_repository import ITitleRepository
from app.infrastructure.db.models import TitleModel
from app.infrastructure.db.mappers import to_title


class MySQLTitleRepository(ITitleRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, title: Title) -> Title:
        m = TitleModel(user_id=title.user_id, tmdb_id=title.tmdb_id,
                       tmdb_type=title.tmdb_type, personal_note=title.personal_note,
                       mood=title.mood, score=title.score)
        self.db.add(m); self.db.commit(); self.db.refresh(m)
        return to_title(m)

    def update(self, title: Title) -> Title:
        m = self.db.query(TitleModel).filter(TitleModel.id == title.id).first()
        m.personal_note = title.personal_note
        m.mood          = title.mood
        m.score         = title.score
        m.updated_at    = datetime.utcnow()
        self.db.commit(); self.db.refresh(m)
        return to_title(m)

    def delete(self, title_id: int) -> bool:
        m = self.db.query(TitleModel).filter(TitleModel.id == title_id).first()
        if not m: return False
        self.db.delete(m); self.db.commit()
        return True

    def find_by_id(self, title_id: int) -> Optional[Title]:
        m = self.db.query(TitleModel).filter(TitleModel.id == title_id).first()
        return to_title(m) if m else None

    def find_by_user(self, user_id: int) -> List[Title]:
        return [to_title(m) for m in
                self.db.query(TitleModel)
                .filter(TitleModel.user_id == user_id)
                .order_by(TitleModel.created_at.desc()).all()]

    def find_by_tmdb(self, user_id: int, tmdb_id: int) -> Optional[Title]:
        m = self.db.query(TitleModel).filter(
            TitleModel.user_id == user_id,
            TitleModel.tmdb_id == tmdb_id).first()
        return to_title(m) if m else None

    def find_all_recent(self, limit: int = 30) -> List[Title]:
        return [to_title(m) for m in
                self.db.query(TitleModel)
                .order_by(TitleModel.created_at.desc())
                .limit(limit).all()]
