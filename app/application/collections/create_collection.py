from typing import Optional
from app.domain.entities.collection import Collection
from app.domain.ports.collection_repository import ICollectionRepository

class CreateCollectionUseCase:
    def __init__(self, repo: ICollectionRepository):
        self.repo = repo

    def execute(self, user_id: int, name: str, description: Optional[str] = None,
                cover_color: str = "#1a1a2e") -> Collection:
        col = Collection(user_id=user_id, name=name, description=description, cover_color=cover_color)
        return self.repo.save(col)
