"""
FreeToGame API client - No API key or signup required.
https://www.freetogame.com/api-doc
Provides 400+ free-to-play games with genres, descriptions, and links.
"""

import aiohttp
import random
from typing import Optional


class FreeToGameClient:
    """Client for the FreeToGame free-to-play games API. No authentication needed."""

    BASE_URL = "https://www.freetogame.com/api"

    async def get_games(
        self,
        platform: str = "",
        category: str = "",
        sort_by: str = "popularity",
    ) -> list[dict]:
        """Fetch games with optional platform, category, and sort filters."""
        params = {}
        if platform:
            params["platform"] = platform
        if category:
            params["category"] = category
        if sort_by:
            params["sort-by"] = sort_by

        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(f"{self.BASE_URL}/games", params=params or None) as resp:
                    if resp.status != 200:
                        return []
                    return await resp.json()
            except Exception:
                return []

    async def get_games_filtered(
        self,
        tag: str = "",
        platform: str = "",
        sort: str = "popularity",
    ) -> list[dict]:
        """Use filter endpoint for tag-based search (e.g. mmorpg.fantasy.pvp)."""
        params = {}
        if tag:
            params["tag"] = tag
        if platform:
            params["platform"] = platform
        if sort:
            params["sort"] = sort

        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(f"{self.BASE_URL}/filter", params=params or None) as resp:
                    if resp.status != 200:
                        return []
                    return await resp.json()
            except Exception:
                return []

    async def get_game_details(self, game_id: int) -> Optional[dict]:
        """Fetch full details for a specific game."""
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(f"{self.BASE_URL}/game", params={"id": game_id}) as resp:
                    if resp.status != 200:
                        return None
                    return await resp.json()
            except Exception:
                return None

    async def find_best_match(
        self,
        category: str = "",
        platform: str = "all",
        tags: list[str] = None,
    ) -> Optional[dict]:
        """Find a matching game based on quiz preferences."""
        games = []

        if tags:
            tag_str = ".".join(tags[:3])  # FreeToGame uses dot-separated tags
            games = await self.get_games_filtered(tag=tag_str, platform=platform or "all")
        if category and not games:
            games = await self.get_games(platform=platform or "all", category=category, sort_by="popularity")
        if not games:
            games = await self.get_games(platform=platform or "all", sort_by="popularity")

        if not games:
            return None

        top_pool = games[:min(15, len(games))]
        return random.choice(top_pool)
