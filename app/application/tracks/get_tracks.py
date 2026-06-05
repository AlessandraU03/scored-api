from typing import List
from fastapi import HTTPException, status
from app.domain.entities.track import Track
from app.domain.ports.track_repository import ITrackRepository

class GetTracksByTitleUseCase:
    def __init__(self, repo: ITrackRepository):
        self.repo = repo

    def execute(self, title_id: int) -> List[Track]:
        return self.repo.find_by_title(title_id)

class GetTrackByIdUseCase:
    def __init__(self, repo: ITrackRepository):
        self.repo = repo

    def execute(self, track_id: int, user_id: int) -> Track:
        track = self.repo.find_by_id(track_id)
        if not track:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Track no encontrado.")
        if track.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Sin permiso.")
        return track
