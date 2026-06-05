from typing import Optional
from fastapi import HTTPException, status
from app.domain.entities.track import Track
from app.domain.ports.track_repository import ITrackRepository

class UpdateTrackUseCase:
    def __init__(self, repo: ITrackRepository):
        self.repo = repo

    def execute(self, track_id: int, user_id: int, scene_description: Optional[str] = None,
                position: Optional[int] = None, album: Optional[str] = None) -> Track:
        track = self.repo.find_by_id(track_id)
        if not track:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Track no encontrado.")
        if track.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Sin permiso.")
        track.update(scene_description=scene_description, position=position, album=album)
        return self.repo.update(track)
