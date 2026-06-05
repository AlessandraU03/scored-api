from app.domain.entities.like import Like
from app.domain.ports.like_repository import ILikeRepository


class ToggleLikeUseCase:
    """Like/Unlike toggle — si ya existe lo quita, si no existe lo crea."""
    def __init__(self, repo: ILikeRepository):
        self.repo = repo

    def execute(self, user_id: int, track_id: int) -> dict:
        existing = self.repo.find(user_id, track_id)
        if existing:
            self.repo.delete(user_id, track_id)
            liked = False
        else:
            self.repo.save(Like(user_id=user_id, track_id=track_id))
            liked = True
        count = self.repo.count_by_track(track_id)
        return {"liked": liked, "count": count}
