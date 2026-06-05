from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.domain.value_objects.mood import Mood


class TitleCreateRequest(BaseModel):
    tmdb_id:       int
    tmdb_type:     str = "movie"   # "movie" | "tv"
    personal_note: Optional[str]   = None
    mood:          Optional[Mood]  = None
    score:         Optional[float] = Field(None, ge=0.5, le=5.0)


class TitleUpdateRequest(BaseModel):
    personal_note: Optional[str]   = None
    mood:          Optional[Mood]  = None
    score:         Optional[float] = Field(None, ge=0.5, le=5.0)


class TitleResponse(BaseModel):
    id:            int
    user_id:       int
    tmdb_id:       int
    tmdb_type:     str
    personal_note: Optional[str]  = None
    mood:          Optional[Mood] = None
    score:         Optional[float] = None
    created_at:    datetime
    updated_at:    datetime
    model_config = {"from_attributes": True}


class TMDBSearchResult(BaseModel):
    """Resultado de búsqueda TMDB — no se persiste."""
    tmdb_id:      int
    tmdb_type:    str
    title:        str
    year:         Optional[str]  = None
    poster_url:   Optional[str]  = None
    overview:     Optional[str]  = None
    vote_average: Optional[float] = None


class TMDBDetailResponse(BaseModel):
    """Detalle completo de TMDB + datos del usuario si tiene el título."""
    tmdb_id:      int
    tmdb_type:    str
    title:        str
    year:         Optional[str]   = None
    overview:     Optional[str]   = None
    poster_url:   Optional[str]   = None
    backdrop_url: Optional[str]   = None
    director:     Optional[str]   = None
    genres:       list            = []
    vote_average: Optional[float] = None
    runtime:      Optional[int]   = None
    # Datos del usuario (None si no lo tiene en su vault)
    user_title:   Optional[TitleResponse] = None
