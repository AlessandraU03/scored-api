from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.infrastructure.http.dependencies import get_current_user_id
from app.infrastructure.db.like_repo_impl import MySQLLikeRepository
from app.application.likes.toggle_like import ToggleLikeUseCase

router = APIRouter(prefix="/likes", tags=["Likes"])


@router.post("/{track_id}")
def toggle_like(
    track_id: int,
    uid=Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    """Toggle like en un track — si ya existe lo quita, si no lo agrega."""
    repo = MySQLLikeRepository(db)
    uc   = ToggleLikeUseCase(repo)
    return uc.execute(user_id=uid, track_id=track_id)
