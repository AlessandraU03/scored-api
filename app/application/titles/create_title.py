from typing import Optional
from fastapi import HTTPException, status
from app.domain.entities.title import Title
from app.domain.entities.activity import Activity
from app.domain.ports.title_repository import ITitleRepository
from app.domain.ports.activity_repository import IActivityRepository
from app.domain.value_objects.mood import Mood


class CreateTitleUseCase:
    def __init__(self, title_repo: ITitleRepository, activity_repo: IActivityRepository):
        self.title_repo    = title_repo
        self.activity_repo = activity_repo

    def execute(self, user_id: int, tmdb_id: int, tmdb_type: str,
                personal_note: Optional[str] = None,
                mood: Optional[Mood] = None,
                score: Optional[float] = None) -> Title:
        # Evitar duplicados — un usuario no puede tener el mismo título dos veces
        existing = self.title_repo.find_by_tmdb(user_id, tmdb_id)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya tienes este título en tu vault.")

        title = Title(user_id=user_id, tmdb_id=tmdb_id, tmdb_type=tmdb_type,
                      personal_note=personal_note, mood=mood, score=score)
        saved = self.title_repo.save(title)

        # Registrar en el feed global
        self.activity_repo.save(Activity(
            user_id=user_id, title_id=saved.id, action_type="added_title"))

        return saved
