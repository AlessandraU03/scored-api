from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ActivityResponse(BaseModel):
    id:          int
    user_id:     int
    username:    str
    avatar_url:  Optional[str] = None
    action_type: str           # "added_title" | "added_track"
    title_id:    int
    tmdb_id:     int
    tmdb_type:   str
    track_id:    Optional[int] = None
    song_name:   Optional[str] = None
    artist:      Optional[str] = None
    cover_url:   Optional[str] = None
    created_at:  datetime
    model_config = {"from_attributes": True}


class ProfileResponse(BaseModel):
    user_id:        int
    username:       str
    bio:            Optional[str] = None
    avatar_url:     Optional[str] = None
    titles_count:   int
    tracks_count:   int
    is_own:         bool
    model_config = {"from_attributes": True}
