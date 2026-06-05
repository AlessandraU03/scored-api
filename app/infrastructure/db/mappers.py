from app.domain.entities.user       import User
from app.domain.entities.title      import Title
from app.domain.entities.track      import Track
from app.domain.entities.collection import Collection
from app.domain.entities.like       import Like
from app.domain.entities.activity   import Activity
from app.infrastructure.db.models  import (
    UserModel, TitleModel, TrackModel,
    CollectionModel, LikeModel, ActivityModel
)


def to_user(m: UserModel) -> User:
    return User(id=m.id, username=m.username, email=m.email,
                hashed_password=m.hashed_password, is_active=m.is_active,
                created_at=m.created_at)

def to_title(m: TitleModel) -> Title:
    return Title(id=m.id, user_id=m.user_id, tmdb_id=m.tmdb_id,
                 tmdb_type=m.tmdb_type, personal_note=m.personal_note,
                 mood=m.mood, score=m.score,
                 created_at=m.created_at, updated_at=m.updated_at)

def to_track(m: TrackModel) -> Track:
    return Track(id=m.id, title_id=m.title_id, user_id=m.user_id,
                 song_name=m.song_name, artist=m.artist,
                 scene_description=m.scene_description, album=m.album,
                 spotify_id=m.spotify_id, cover_url=m.cover_url,
                 preview_url=m.preview_url, position=m.position,
                 created_at=m.created_at, updated_at=m.updated_at)

def to_collection(m: CollectionModel) -> Collection:
    return Collection(id=m.id, user_id=m.user_id, name=m.name,
                      description=m.description, cover_color=m.cover_color,
                      created_at=m.created_at, updated_at=m.updated_at)

def to_like(m: LikeModel) -> Like:
    return Like(id=m.id, user_id=m.user_id, track_id=m.track_id,
                created_at=m.created_at)

def to_activity(m: ActivityModel) -> Activity:
    return Activity(id=m.id, user_id=m.user_id, title_id=m.title_id,
                    track_id=m.track_id, action_type=m.action_type,
                    created_at=m.created_at)
