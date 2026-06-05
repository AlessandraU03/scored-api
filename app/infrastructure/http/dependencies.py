from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from jose import JWTError

from app.core.database import get_db
from app.core.security import decode_token

from app.infrastructure.db.user_repo_impl       import MySQLUserRepository
from app.infrastructure.db.title_repo_impl      import MySQLTitleRepository
from app.infrastructure.db.track_repo_impl      import MySQLTrackRepository
from app.infrastructure.db.collection_repo_impl import MySQLCollectionRepository
from app.infrastructure.db.activity_repo_impl   import MySQLActivityRepository
from app.infrastructure.external.spotify_service import SpotifyService
from app.infrastructure.external.tmdb_service    import TMDBService

from app.application.auth.register_user           import RegisterUserUseCase
from app.application.auth.login_user              import LoginUserUseCase
from app.application.titles.create_title          import CreateTitleUseCase
from app.application.titles.update_title          import UpdateTitleUseCase
from app.application.titles.delete_title          import DeleteTitleUseCase
from app.application.titles.get_titles            import GetTitlesUseCase, GetTitleByIdUseCase
from app.application.tracks.create_track          import CreateTrackUseCase
from app.application.tracks.update_track          import UpdateTrackUseCase
from app.application.tracks.delete_track          import DeleteTrackUseCase
from app.application.tracks.get_tracks            import GetTracksByTitleUseCase, GetTrackByIdUseCase
from app.application.collections.create_collection import CreateCollectionUseCase
from app.application.collections.update_collection import UpdateCollectionUseCase
from app.application.collections.delete_collection import DeleteCollectionUseCase
from app.application.collections.get_collections   import GetCollectionsUseCase, GetCollectionByIdUseCase

bearer = HTTPBearer()


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(bearer)) -> int:
    try:
        payload = decode_token(credentials.credentials)
        return int(payload.get("sub"))
    except (JWTError, TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado.",
            headers={"WWW-Authenticate": "Bearer"},
        )

# Repos
def get_user_repo(db: Session = Depends(get_db)):         return MySQLUserRepository(db)
def get_title_repo(db: Session = Depends(get_db)):        return MySQLTitleRepository(db)
def get_track_repo(db: Session = Depends(get_db)):        return MySQLTrackRepository(db)
def get_collection_repo(db: Session = Depends(get_db)):   return MySQLCollectionRepository(db)
def get_activity_repo(db: Session = Depends(get_db)):     return MySQLActivityRepository(db)
def get_spotify():                                         return SpotifyService()
def get_tmdb():                                            return TMDBService()

# Auth
def get_register_uc(r=Depends(get_user_repo)):   return RegisterUserUseCase(r)
def get_login_uc(r=Depends(get_user_repo)):       return LoginUserUseCase(r)

# Titles
def get_create_title_uc(tr=Depends(get_title_repo), ar=Depends(get_activity_repo)):
    return CreateTitleUseCase(tr, ar)
def get_update_title_uc(r=Depends(get_title_repo)): return UpdateTitleUseCase(r)
def get_delete_title_uc(r=Depends(get_title_repo)): return DeleteTitleUseCase(r)
def get_titles_uc(r=Depends(get_title_repo)):        return GetTitlesUseCase(r)
def get_title_by_id_uc(r=Depends(get_title_repo)):   return GetTitleByIdUseCase(r)

# Tracks
def get_create_track_uc(tr=Depends(get_track_repo), ti=Depends(get_title_repo), ar=Depends(get_activity_repo)):
    return CreateTrackUseCase(tr, ti, ar)
def get_update_track_uc(r=Depends(get_track_repo)):      return UpdateTrackUseCase(r)
def get_delete_track_uc(r=Depends(get_track_repo)):      return DeleteTrackUseCase(r)
def get_tracks_by_title_uc(r=Depends(get_track_repo)):   return GetTracksByTitleUseCase(r)
def get_track_by_id_uc(r=Depends(get_track_repo)):       return GetTrackByIdUseCase(r)

# Collections
def get_create_col_uc(r=Depends(get_collection_repo)): return CreateCollectionUseCase(r)
def get_update_col_uc(r=Depends(get_collection_repo)): return UpdateCollectionUseCase(r)
def get_delete_col_uc(r=Depends(get_collection_repo)): return DeleteCollectionUseCase(r)
def get_cols_uc(r=Depends(get_collection_repo)):        return GetCollectionsUseCase(r)
def get_col_by_id_uc(r=Depends(get_collection_repo)):   return GetCollectionByIdUseCase(r)
