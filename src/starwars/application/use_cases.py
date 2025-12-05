from __future__ import annotations
from dataclasses import dataclass
from strawberry.exceptions import GraphQLError

from starwars.domain.repositories import CharacterRepository, FilmRepository, PlanetRepository

@dataclass(frozen=True)
class CreatePlanet:
    planets: PlanetRepository

    def execute(self, *, name: str, climate: str = "", terrain: str = "", population: int | None = None):
        if not name.strip():
            raise GraphQLError("Planet name is required.")
        return self.planets.create(name=name.strip(), climate=climate, terrain=terrain, population=population)

@dataclass(frozen=True)
class CreateFilm:
    films: FilmRepository
    planets: PlanetRepository

    def execute(
        self,
        *,
        title: str,
        episode_id: int | None = None,
        opening_crawl: str = "",
        director: str = "",
        producers: list[str] | None = None,
        planet_ids: list[int] | None = None,
    ):
        if not title.strip():
            raise GraphQLError("Film title is required.")

        if planet_ids:
            existing = self.planets.get_many_by_ids(planet_ids)
            if len(existing) != len(set(planet_ids)):
                raise GraphQLError("One or more planetIds do not exist.")

        return self.films.create(
            title=title.strip(),
            episode_id=episode_id,
            opening_crawl=opening_crawl,
            director=director,
            producers=producers or [],
            planet_ids=planet_ids or [],
        )

@dataclass(frozen=True)
class CreateCharacter:
    characters: CharacterRepository
    films: FilmRepository

    def execute(self, *, name: str, gender: str = "", birth_year: str = "", film_ids: list[int] | None = None):
        if not name.strip():
            raise GraphQLError("Character name is required.")

        if film_ids:
            existing = self.films.get_many_by_ids(film_ids)
            if len(existing) != len(set(film_ids)):
                raise GraphQLError("One or more filmIds do not exist.")

        return self.characters.create(name=name.strip(), gender=gender, birth_year=birth_year, film_ids=film_ids or [])