from fastapi import HTTPException, status
from app.domain.ports.collection_repository import ICollectionRepository

class DeleteCollectionUseCase:
    def __init__(self, repo: ICollectionRepository):
        self.repo = repo

    def execute(self, collection_id: int, user_id: int) -> bool:
        col = self.repo.find_by_id(collection_id)
        if not col:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Colección no encontrada.")
        if col.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Sin permiso.")
        return self.repo.delete(collection_id)
