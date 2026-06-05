import httpx
from typing import List, Optional
from fastapi import HTTPException, status
from app.core.config import settings


class SpotifyService:
    """
    Servicio de integración con la API de Spotify.
    Usa el flujo client_credentials — no requiere login del usuario.
    """
    TOKEN_URL  = "https://accounts.spotify.com/api/token"
    SEARCH_URL = "https://api.spotify.com/v1/search"

    def __init__(self):
        self._token: Optional[str] = None

    def _get_token(self) -> str:
        """Obtiene un token de acceso usando client credentials."""
        response = httpx.post(
            self.TOKEN_URL,
            data={"grant_type": "client_credentials"},
            auth=(settings.SPOTIFY_CLIENT_ID, settings.SPOTIFY_CLIENT_SECRET),
        )
        if response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="No se pudo conectar con Spotify.",
            )
        return response.json()["access_token"]

    def search_tracks(self, query: str, limit: int = 10) -> List[dict]:
        """
        Busca canciones en Spotify.
        Retorna lista con: id, name, artist, album, cover_url, preview_url.
        """
        token = self._get_token()
        response = httpx.get(
            self.SEARCH_URL,
            params={"q": query, "type": "track", "limit": limit},
            headers={"Authorization": f"Bearer {token}"},
        )
        if response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="Error al buscar en Spotify.",
            )
        items = response.json().get("tracks", {}).get("items", [])
        results = []
        for item in items:
            album  = item.get("album", {})
            images = album.get("images", [])
            results.append({
                "spotify_id":   item.get("id"),
                "song_name":    item.get("name"),
                "artist":       ", ".join(a["name"] for a in item.get("artists", [])),
                "album":        album.get("name"),
                "cover_url":    images[0]["url"] if images else None,
                "preview_url":  item.get("preview_url"),
            })
        return results
