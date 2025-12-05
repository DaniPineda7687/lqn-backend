from __future__ import annotations
from typing import Protocol, Iterable
from starwars.models import Character, Film, Planet

class PlanetRepository(Protocol):
    def create(self, *, name: str, climate: str = "", terrain: str = "", population: int | None = None) -> Planet: ...
    def get_many_by_ids(self, ids: Iterable[int]) -> list[Planet]: ...

class FilmRepository(Protocol):
    def create(
        self,
        *,
        title: str,
        episode_id: int | None = None,
        opening_crawl: str = "",
        director: str = "",
        producers: list[str] | None = None,
        planet_ids: list[int] | None = None,
    ) -> Film: ...
    def get_many_by_ids(self, ids: Iterable[int]) -> list[Film]: ...

class CharacterRepository(Protocol):
    def create(self, *, name: str, gender: str = "", birth_year: str = "", film_ids: list[int] | None = None) -> Character: ...