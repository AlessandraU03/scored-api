from fastapi import HTTPException, status
from app.domain.ports.track_repository import ITrackRepository

class DeleteTrackUseCase:
    def __init__(self, repo: ITrackRepository):
        self.repo = repo

    def execute(self, track_id: int, user_id: int) -> bool:
        track = self.repo.find_by_id(track_id)
        if not track:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Track no encontrado.")
        if track.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Sin permiso.")
        return self.repo.delete(track_id)
