import httpx
from typing import List, Optional
from fastapi import HTTPException, status
from app.core.config import settings


class TMDBService:
    """
    Servicio de integración con The Movie Database (TMDB).
    API key gratuita en: https://www.themoviedb.org/settings/api
    """
    BASE_URL   = "https://api.themoviedb.org/3"
    IMAGE_BASE = "https://image.tmdb.org/t/p/w500"

    def _headers(self) -> dict:
        return {"Authorization": f"Bearer {settings.TMDB_API_KEY}"}

    def search(self, query: str, page: int = 1) -> List[dict]:
        """
        Busca películas Y series en un solo request (multi-search).
        Retorna lista con: tmdb_id, tmdb_type, title, year, poster_url,
        overview, vote_average.
        """
        response = httpx.get(
            f"{self.BASE_URL}/search/multi",
            params={"query": query, "page": page, "language": "es-MX"},
            headers=self._headers(),
        )
        if response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="Error al buscar en TMDB.",
            )
        results = []
        for item in response.json().get("results", []):
            media_type = item.get("media_type")
            if media_type not in ("movie", "tv"):
                continue
            title = item.get("title") or item.get("name", "")
            date  = item.get("release_date") or item.get("first_air_date", "")
            year  = date[:4] if date else None
            poster = item.get("poster_path")
            results.append({
                "tmdb_id":      item["id"],
                "tmdb_type":    media_type,
                "title":        title,
                "year":         year,
                "poster_url":   f"{self.IMAGE_BASE}{poster}" if poster else None,
                "overview":     item.get("overview", ""),
                "vote_average": round(item.get("vote_average", 0), 1),
            })
        return results

    def get_detail(self, tmdb_id: int, tmdb_type: str) -> Optional[dict]:
        """
        Obtiene detalle completo de una película o serie.
        Incluye director (para películas) o creadores (para series).
        """
        endpoint = "movie" if tmdb_type == "movie" else "tv"
        response = httpx.get(
            f"{self.BASE_URL}/{endpoint}/{tmdb_id}",
            params={"language": "es-MX", "append_to_response": "credits"},
            headers=self._headers(),
        )
        if response.status_code != 200:
            return None
        data = response.json()
        title    = data.get("title") or data.get("name", "")
        date     = data.get("release_date") or data.get("first_air_date", "")
        year     = date[:4] if date else None
        poster   = data.get("poster_path")
        backdrop = data.get("backdrop_path")

        # Extraer director o creador
        director = None
        credits  = data.get("credits", {})
        if tmdb_type == "movie":
            for c in credits.get("crew", []):
                if c.get("job") == "Director":
                    director = c.get("name")
                    break
        else:
            creators = data.get("created_by", [])
            if creators:
                director = creators[0].get("name")

        # Géneros
        genres = [g["name"] for g in data.get("genres", [])]

        return {
            "tmdb_id":      tmdb_id,
            "tmdb_type":    tmdb_type,
            "title":        title,
            "year":         year,
            "overview":     data.get("overview", ""),
            "poster_url":   f"{self.IMAGE_BASE}{poster}"   if poster   else None,
            "backdrop_url": f"{self.IMAGE_BASE}{backdrop}" if backdrop else None,
            "director":     director,
            "genres":       genres,
            "vote_average": round(data.get("vote_average", 0), 1),
            "runtime":      data.get("runtime") or data.get("episode_run_time", [None])[0],
        }
