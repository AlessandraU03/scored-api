from fastapi import APIRouter, Depends, Query
from typing import List
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.infrastructure.schemas.feed_schemas import ActivityResponse, ProfileResponse
from app.infrastructure.http.dependencies import get_current_user_id
from app.infrastructure.db.activity_repo_impl import MySQLActivityRepository
from app.infrastructure.db.user_repo_impl import MySQLUserRepository
from app.infrastructure.db.title_repo_impl import MySQLTitleRepository
from app.infrastructure.db.track_repo_impl import MySQLTrackRepository
from app.infrastructure.db.models import ActivityModel, UserModel, TitleModel, TrackModel

router = APIRouter(tags=["Feed & Profile"])


@router.get("/feed", response_model=List[ActivityResponse])
def get_feed(
    limit:  int = Query(30, le=50),
    offset: int = Query(0),
    uid=Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    """Feed global con actividad reciente de todos los usuarios."""
    rows = (
        db.query(ActivityModel, UserModel, TitleModel, TrackModel)
        .join(UserModel,  ActivityModel.user_id  == UserModel.id)
        .join(TitleModel, ActivityModel.title_id == TitleModel.id)
        .outerjoin(TrackModel, ActivityModel.track_id == TrackModel.id)
        .order_by(ActivityModel.created_at.desc())
        .offset(offset).limit(limit).all()
    )
    result = []
    for activity, user, title, track in rows:
        result.append(ActivityResponse(
            id=activity.id,
            user_id=user.id,
            username=user.username,
            avatar_url=user.avatar_url,
            action_type=activity.action_type,
            title_id=title.id,
            tmdb_id=title.tmdb_id,
            tmdb_type=title.tmdb_type,
            track_id=track.id        if track else None,
            song_name=track.song_name if track else None,
            artist=track.artist       if track else None,
            cover_url=track.cover_url if track else None,
            created_at=activity.created_at,
        ))
    return result


@router.get("/profile/{username}", response_model=ProfileResponse)
def get_profile(
    username: str,
    uid=Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    """Perfil público de un usuario."""
    from fastapi import HTTPException
    user = db.query(UserModel).filter(UserModel.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    titles_count = db.query(TitleModel).filter(TitleModel.user_id == user.id).count()
    tracks_count = db.query(TrackModel).filter(TrackModel.user_id == user.id).count()
    return ProfileResponse(
        user_id=user.id,
        username=user.username,
        bio=user.bio,
        avatar_url=user.avatar_url,
        titles_count=titles_count,
        tracks_count=tracks_count,
        is_own=user.id == uid,
    )


@router.get("/profile/{username}/titles")
def get_profile_titles(
    username: str,
    uid=Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    """Títulos públicos de un usuario."""
    from fastapi import HTTPException
    user = db.query(UserModel).filter(UserModel.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    titles = db.query(TitleModel).filter(TitleModel.user_id == user.id)\
               .order_by(TitleModel.created_at.desc()).all()
    return [{"id": t.id, "tmdb_id": t.tmdb_id, "tmdb_type": t.tmdb_type,
             "mood": t.mood, "score": t.score, "created_at": t.created_at}
            for t in titles]
