from typing import Optional
from fastapi import HTTPException, status
from app.domain.entities.title import Title
from app.domain.ports.title_repository import ITitleRepository
from app.domain.value_objects.mood import Mood


class UpdateTitleUseCase:
    def __init__(self, repo: ITitleRepository):
        self.repo = repo

    def execute(self, title_id: int, user_id: int,
                personal_note: Optional[str] = None,
                mood: Optional[Mood] = None,
                score: Optional[float] = None) -> Title:
        title = self.repo.find_by_id(title_id)
        if not title:
            raise HTTPException(status_code=404, detail="Título no encontrado.")
        if title.user_id != user_id:
            raise HTTPException(status_code=403, detail="Sin permiso.")
        title.update(personal_note=personal_note, mood=mood, score=score)
        return self.repo.update(title)
