from fastapi import HTTPException
from app.domain.ports.user_repository import IUserRepository
from app.domain.ports.title_repository import ITitleRepository
from app.domain.ports.track_repository import ITrackRepository


class GetProfileUseCase:
    def __init__(self, user_repo: IUserRepository,
                 title_repo: ITitleRepository,
                 track_repo: ITrackRepository):
        self.user_repo  = user_repo
        self.title_repo = title_repo
        self.track_repo = track_repo

    def execute(self, username: str, current_user_id: int) -> dict:
        user = self.user_repo.find_by_username(username)
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado.")
        titles = self.title_repo.find_by_user(user.id)
        tracks = self.track_repo.find_by_user(user.id)
        return {
            "user":        user,
            "titles":      titles,
            "tracks":      tracks,
            "is_own":      user.id == current_user_id,
        }
