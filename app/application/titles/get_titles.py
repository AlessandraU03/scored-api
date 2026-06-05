from typing import List
from fastapi import HTTPException
from app.domain.entities.title import Title
from app.domain.ports.title_repository import ITitleRepository


class GetTitlesUseCase:
    def __init__(self, repo: ITitleRepository):
        self.repo = repo

    def execute(self, user_id: int) -> List[Title]:
        return self.repo.find_by_user(user_id)


class GetTitleByIdUseCase:
    def __init__(self, repo: ITitleRepository):
        self.repo = repo

    def execute(self, title_id: int, user_id: int) -> Title:
        title = self.repo.find_by_id(title_id)
        if not title:
            raise HTTPException(status_code=404, detail="Título no encontrado.")
        if title.user_id != user_id:
            raise HTTPException(status_code=403, detail="Sin permiso.")
        return title
