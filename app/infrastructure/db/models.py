from sqlalchemy import (Column, Integer, String, Boolean, Text,
                        DateTime, ForeignKey, Float, Enum as SAEnum,
                        UniqueConstraint)
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base
from app.domain.value_objects.mood import Mood


def _enum(enum_class):
    return SAEnum(enum_class, values_callable=lambda e: [m.value for m in e])


class UserModel(Base):
    __tablename__ = "users"
    id              = Column(Integer, primary_key=True, autoincrement=True)
    username        = Column(String(50), unique=True, nullable=False, index=True)
    email           = Column(String(120), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    is_active       = Column(Boolean, default=True, nullable=False)
    bio             = Column(String(300), nullable=True)
    avatar_url      = Column(String(500), nullable=True)
    created_at      = Column(DateTime, default=datetime.utcnow, nullable=False)

    titles      = relationship("TitleModel",      back_populates="user", cascade="all, delete-orphan")
    tracks      = relationship("TrackModel",      back_populates="user", cascade="all, delete-orphan")
    collections = relationship("CollectionModel", back_populates="user", cascade="all, delete-orphan")
    likes       = relationship("LikeModel",       back_populates="user", cascade="all, delete-orphan")
    activities  = relationship("ActivityModel",   back_populates="user", cascade="all, delete-orphan")


class TitleModel(Base):
    """
    Solo guarda lo que el usuario aporta.
    Nombre, poster, año, director vienen de TMDB en tiempo real.
    """
    __tablename__ = "titles"
    __table_args__ = (
        UniqueConstraint("user_id", "tmdb_id", name="uq_user_tmdb"),
    )
    id            = Column(Integer, primary_key=True, autoincrement=True)
    user_id       = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    tmdb_id       = Column(Integer, nullable=False, index=True)
    tmdb_type     = Column(String(10), nullable=False, default="movie")  # "movie" | "tv"
    personal_note = Column(Text, nullable=True)
    mood          = Column(_enum(Mood), nullable=True)
    score         = Column(Float, nullable=True)   # 0.5 a 5.0
    created_at    = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at    = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user              = relationship("UserModel",            back_populates="titles")
    tracks            = relationship("TrackModel",           back_populates="title", cascade="all, delete-orphan")
    collection_titles = relationship("CollectionTitleModel", back_populates="title", cascade="all, delete-orphan")
    activities        = relationship("ActivityModel",        back_populates="title", cascade="all, delete-orphan")


class TrackModel(Base):
    __tablename__ = "tracks"
    id                = Column(Integer, primary_key=True, autoincrement=True)
    title_id          = Column(Integer, ForeignKey("titles.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id           = Column(Integer, ForeignKey("users.id",  ondelete="CASCADE"), nullable=False, index=True)
    song_name         = Column(String(200), nullable=False)
    artist            = Column(String(150), nullable=False)
    scene_description = Column(Text, nullable=False)
    album             = Column(String(200), nullable=True)
    spotify_id        = Column(String(50),  nullable=True)
    cover_url         = Column(String(500), nullable=True)
    preview_url       = Column(String(500), nullable=True)
    position          = Column(Integer, default=0, nullable=False)
    created_at        = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at        = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    title  = relationship("TitleModel", back_populates="tracks")
    user   = relationship("UserModel",  back_populates="tracks")
    likes  = relationship("LikeModel",  back_populates="track", cascade="all, delete-orphan")


class CollectionModel(Base):
    __tablename__ = "collections"
    id          = Column(Integer, primary_key=True, autoincrement=True)
    user_id     = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name        = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    cover_color = Column(String(7), default="#1a1a2e", nullable=False)
    created_at  = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at  = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user              = relationship("UserModel",            back_populates="collections")
    collection_titles = relationship("CollectionTitleModel", back_populates="collection", cascade="all, delete-orphan")


class CollectionTitleModel(Base):
    __tablename__ = "collection_titles"
    id            = Column(Integer, primary_key=True, autoincrement=True)
    collection_id = Column(Integer, ForeignKey("collections.id", ondelete="CASCADE"), nullable=False)
    title_id      = Column(Integer, ForeignKey("titles.id",      ondelete="CASCADE"), nullable=False)

    collection = relationship("CollectionModel", back_populates="collection_titles")
    title      = relationship("TitleModel",      back_populates="collection_titles")


class LikeModel(Base):
    """Like de un usuario a un track (canción del soundtrack)."""
    __tablename__ = "likes"
    __table_args__ = (
        UniqueConstraint("user_id", "track_id", name="uq_user_track_like"),
    )
    id         = Column(Integer, primary_key=True, autoincrement=True)
    user_id    = Column(Integer, ForeignKey("users.id",   ondelete="CASCADE"), nullable=False, index=True)
    track_id   = Column(Integer, ForeignKey("tracks.id",  ondelete="CASCADE"), nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user  = relationship("UserModel",  back_populates="likes")
    track = relationship("TrackModel", back_populates="likes")


class ActivityModel(Base):
    """Feed global — cada vez que alguien agrega título o track."""
    __tablename__ = "activity_feed"
    id          = Column(Integer, primary_key=True, autoincrement=True)
    user_id     = Column(Integer, ForeignKey("users.id",   ondelete="CASCADE"), nullable=False, index=True)
    title_id    = Column(Integer, ForeignKey("titles.id",  ondelete="CASCADE"), nullable=False, index=True)
    track_id    = Column(Integer, ForeignKey("tracks.id",  ondelete="CASCADE"), nullable=True)
    action_type = Column(String(30), nullable=False)  # "added_title" | "added_track"
    created_at  = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    user  = relationship("UserModel",  back_populates="activities")
    title = relationship("TitleModel", back_populates="activities")
