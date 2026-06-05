from typing import Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from app.domain.entities.collection import Collection
from app.domain.ports.collection_repository import ICollectionRepository
from app.infrastructure.db.models import CollectionModel, CollectionTitleModel
from app.infrastructure.db.mappers import to_collection

class MySQLCollectionRepository(ICollectionRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, col: Collection) -> Collection:
        m = CollectionModel(user_id=col.user_id, name=col.name,
                            description=col.description, cover_color=col.cover_color)
        self.db.add(m); self.db.commit(); self.db.refresh(m)
        return to_collection(m)

    def update(self, col: Collection) -> Collection:
        m = self.db.query(CollectionModel).filter(CollectionModel.id == col.id).first()
        m.name = col.name; m.description = col.description
        m.cover_color = col.cover_color; m.updated_at = datetime.utcnow()
        self.db.commit(); self.db.refresh(m)
        return to_collection(m)

    def delete(self, collection_id: int) -> bool:
        m = self.db.query(CollectionModel).filter(CollectionModel.id == collection_id).first()
        if not m: return False
        self.db.delete(m); self.db.commit()
        return True

    def find_by_id(self, collection_id: int) -> Optional[Collection]:
        m = self.db.query(CollectionModel).filter(CollectionModel.id == collection_id).first()
        return to_collection(m) if m else None

    def find_by_user(self, user_id: int) -> List[Collection]:
        return [to_collection(m) for m in self.db.query(CollectionModel).filter(
            CollectionModel.user_id == user_id).all()]

    def add_title(self, collection_id: int, title_id: int) -> bool:
        exists = self.db.query(CollectionTitleModel).filter(
            CollectionTitleModel.collection_id == collection_id,
            CollectionTitleModel.title_id == title_id).first()
        if exists: return False
        self.db.add(CollectionTitleModel(collection_id=collection_id, title_id=title_id))
        self.db.commit()
        return True

    def remove_title(self, collection_id: int, title_id: int) -> bool:
        p = self.db.query(CollectionTitleModel).filter(
            CollectionTitleModel.collection_id == collection_id,
            CollectionTitleModel.title_id == title_id).first()
        if not p: return False
        self.db.delete(p); self.db.commit()
        return True

    def get_titles_in_collection(self, collection_id: int) -> List[int]:
        rows = self.db.query(CollectionTitleModel).filter(
            CollectionTitleModel.collection_id == collection_id).all()
        return [r.title_id for r in rows]
