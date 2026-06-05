from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TrackCreateRequest(BaseModel):
    title_id:          int
    song_name:         str
    artist:            str
    scene_description: str
    album:             Optional[str] = None
    spotify_id:        Optional[str] = None
    cover_url:         Optional[str] = None
    preview_url:       Optional[str] = None
    position:          int = 0


class TrackUpdateRequest(BaseModel):
    scene_description: Optional[str] = None
    position:          Optional[int] = None
    album:             Optional[str] = None


class TrackResponse(BaseModel):
    id:                int
    title_id:          int
    user_id:           int
    song_name:         str
    artist:            str
    scene_description: str
    album:             Optional[str]  = None
    spotify_id:        Optional[str]  = None
    cover_url:         Optional[str]  = None
    preview_url:       Optional[str]  = None
    position:          int
    likes_count:       int = 0
    liked_by_me:       bool = False
    created_at:        datetime
    updated_at:        datetime
    model_config = {"from_attributes": True}
