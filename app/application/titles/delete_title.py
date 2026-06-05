from fastapi import HTTPException
from app.domain.ports.title_repository import ITitleRepository


class DeleteTitleUseCase:
    def __init__(self, repo: ITitleRepository):
        self.repo = repo

    def execute(self, title_id: int, user_id: int) -> bool:
        title = self.repo.find_by_id(title_id)
        if not title:
            raise HTTPException(status_code=404, detail="Título no encontrado.")
        if title.user_id != user_id:
            raise HTTPException(status_code=403, detail="Sin permiso.")
        return self.repo.delete(title_id)
