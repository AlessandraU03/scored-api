from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine
from app.infrastructure.db.models import Base
from app.infrastructure.http.auth_router        import router as auth_router
from app.infrastructure.http.titles_router      import router as titles_router
from app.infrastructure.http.tracks_router      import router as tracks_router
from app.infrastructure.http.collections_router import router as collections_router
from app.infrastructure.http.feed_router        import router as feed_router
from app.infrastructure.http.likes_router       import router as likes_router

app = FastAPI(
    title="Scored API",
    description="Red social para construir el soundtrack de tus películas y series.",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router,        prefix="/api/v1")
app.include_router(titles_router,      prefix="/api/v1")
app.include_router(tracks_router,      prefix="/api/v1")
app.include_router(collections_router, prefix="/api/v1")
app.include_router(feed_router,        prefix="/api/v1")
app.include_router(likes_router,       prefix="/api/v1")

@app.on_event("startup")
def startup_event():
    """Crear tablas al iniciar la aplicación"""
    Base.metadata.create_all(bind=engine)

@app.get("/", tags=["Health"])
def health():
    return {"status": "ok", "app": "Scored API", "version": "2.0.0"}