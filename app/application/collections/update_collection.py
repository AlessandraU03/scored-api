from typing import Optional
from fastapi import HTTPException, status
from app.domain.entities.collection import Collection
from app.domain.ports.collection_repository import ICollectionRepository

class UpdateCollectionUseCase:
    def __init__(self, repo: ICollectionRepository):
        self.repo = repo

    def execute(self, collection_id: int, user_id: int, name: Optional[str] = None,
                description: Optional[str] = None, cover_color: Optional[str] = None) -> Collection:
        col = self.repo.find_by_id(collection_id)
        if not col:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Colección no encontrada.")
        if col.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Sin permiso.")
        col.update(name=name, description=description, cover_color=cover_color)
        return self.repo.update(col)
