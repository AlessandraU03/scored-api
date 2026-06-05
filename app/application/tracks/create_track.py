from typing import Optional
from fastapi import HTTPException, status
from app.domain.entities.track import Track
from app.domain.entities.activity import Activity
from app.domain.ports.track_repository import ITrackRepository
from app.domain.ports.title_repository import ITitleRepository
from app.domain.ports.activity_repository import IActivityRepository


class CreateTrackUseCase:
    def __init__(self, track_repo: ITrackRepository,
                 title_repo: ITitleRepository,
                 activity_repo: IActivityRepository):
        self.track_repo    = track_repo
        self.title_repo    = title_repo
        self.activity_repo = activity_repo

    def execute(self, user_id: int, title_id: int, song_name: str,
                artist: str, scene_description: str,
                album: Optional[str] = None, spotify_id: Optional[str] = None,
                cover_url: Optional[str] = None, preview_url: Optional[str] = None,
                position: int = 0) -> Track:
        title = self.title_repo.find_by_id(title_id)
        if not title:
            raise HTTPException(status_code=404, detail="Título no encontrado.")
        if title.user_id != user_id:
            raise HTTPException(status_code=403, detail="Sin permiso.")

        track = Track(title_id=title_id, user_id=user_id, song_name=song_name,
                      artist=artist, scene_description=scene_description,
                      album=album, spotify_id=spotify_id, cover_url=cover_url,
                      preview_url=preview_url, position=position)
        saved = self.track_repo.save(track)

        # Registrar en el feed global
        self.activity_repo.save(Activity(
            user_id=user_id, title_id=title_id,
            track_id=saved.id, action_type="added_track"))

        return saved
