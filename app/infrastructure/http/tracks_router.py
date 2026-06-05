from fastapi import APIRouter, Depends
from typing import List
from app.infrastructure.schemas.track_schemas import TrackCreateRequest, TrackUpdateRequest, TrackResponse
from app.infrastructure.http.dependencies import (
    get_current_user_id, get_create_track_uc, get_update_track_uc,
    get_delete_track_uc, get_tracks_by_title_uc, get_track_by_id_uc,
    get_spotify,
)

router = APIRouter(prefix="/tracks", tags=["Tracks"])

@router.get("/search")
def search_spotify(q: str, uid=Depends(get_current_user_id), spotify=Depends(get_spotify)):
    """Busca canciones en Spotify para asignar al soundtrack."""
    return spotify.search_tracks(query=q)

@router.post("", response_model=TrackResponse, status_code=201)
def create_track(body: TrackCreateRequest, uid=Depends(get_current_user_id), uc=Depends(get_create_track_uc)):
    return uc.execute(user_id=uid, **body.model_dump())

@router.get("/title/{title_id}", response_model=List[TrackResponse])
def get_tracks_by_title(title_id: int, uid=Depends(get_current_user_id), uc=Depends(get_tracks_by_title_uc)):
    return uc.execute(title_id=title_id)

@router.get("/{track_id}", response_model=TrackResponse)
def get_track(track_id: int, uid=Depends(get_current_user_id), uc=Depends(get_track_by_id_uc)):
    return uc.execute(track_id=track_id, user_id=uid)

@router.put("/{track_id}", response_model=TrackResponse)
def update_track(track_id: int, body: TrackUpdateRequest, uid=Depends(get_current_user_id), uc=Depends(get_update_track_uc)):
    return uc.execute(track_id=track_id, user_id=uid, **body.model_dump(exclude_none=True))

@router.delete("/{track_id}", status_code=204)
def delete_track(track_id: int, uid=Depends(get_current_user_id), uc=Depends(get_delete_track_uc)):
    uc.execute(track_id=track_id, user_id=uid)
