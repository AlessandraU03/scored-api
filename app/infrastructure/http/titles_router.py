from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from app.infrastructure.schemas.title_schemas import (
    TitleCreateRequest, TitleUpdateRequest, TitleResponse,
    TMDBSearchResult, TMDBDetailResponse,
)
from app.infrastructure.http.dependencies import (
    get_current_user_id, get_create_title_uc, get_update_title_uc,
    get_delete_title_uc, get_titles_uc, get_title_by_id_uc,
    get_title_repo, get_tmdb, get_activity_repo,
)

router = APIRouter(prefix="/titles", tags=["Titles"])


@router.get("/search", response_model=List[TMDBSearchResult])
def search_tmdb(q: str = Query(..., min_length=2),
                uid=Depends(get_current_user_id),
                tmdb=Depends(get_tmdb)):
    """Busca películas y series en TMDB."""
    return tmdb.search(q)


@router.get("/tmdb/{tmdb_type}/{tmdb_id}", response_model=TMDBDetailResponse)
def get_tmdb_detail(tmdb_id: int, tmdb_type: str,
                    uid=Depends(get_current_user_id),
                    tmdb=Depends(get_tmdb),
                    title_repo=Depends(get_title_repo)):
    """Detalle de TMDB + datos del usuario si ya tiene el título en su vault."""
    detail = tmdb.get_detail(tmdb_id, tmdb_type)
    if not detail:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="No encontrado en TMDB.")
    user_title = title_repo.find_by_tmdb(uid, tmdb_id)
    detail["user_title"] = user_title
    return detail


@router.post("", response_model=TitleResponse, status_code=201)
def create_title(body: TitleCreateRequest,
                 uid=Depends(get_current_user_id),
                 uc=Depends(get_create_title_uc)):
    """Agrega un título al vault del usuario."""
    return uc.execute(user_id=uid, **body.model_dump())


@router.get("", response_model=List[TitleResponse])
def get_titles(uid=Depends(get_current_user_id), uc=Depends(get_titles_uc)):
    """Lista todos los títulos del usuario."""
    return uc.execute(user_id=uid)


@router.get("/{title_id}", response_model=TitleResponse)
def get_title(title_id: int, uid=Depends(get_current_user_id),
              uc=Depends(get_title_by_id_uc)):
    return uc.execute(title_id=title_id, user_id=uid)


@router.put("/{title_id}", response_model=TitleResponse)
def update_title(title_id: int, body: TitleUpdateRequest,
                 uid=Depends(get_current_user_id),
                 uc=Depends(get_update_title_uc)):
    return uc.execute(title_id=title_id, user_id=uid,
                      **body.model_dump(exclude_none=True))


@router.delete("/{title_id}", status_code=204)
def delete_title(title_id: int, uid=Depends(get_current_user_id),
                 uc=Depends(get_delete_title_uc)):
    uc.execute(title_id=title_id, user_id=uid)
