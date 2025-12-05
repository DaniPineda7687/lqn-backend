from __future__ import annotations

import strawberry
from strawberry import relay

from starwars.infrastructure.repositories import DjangoCharacterRepository, DjangoFilmRepository, DjangoPlanetRepository
from starwars.application.use_cases import CreateCharacter, CreateFilm, CreatePlanet
from .types import CharacterType, FilmType, PlanetType
from strawberry.exceptions import GraphQLError

def decode_ids(expected_type: str, ids: list[strawberry.ID]) -> list[int]:
    out: list[int] = []
    for gid in ids:
        parsed = relay.GlobalID.from_id(str(gid))
        if parsed.type_name != expected_type:
            raise GraphQLError(f"Expected {expected_type} id, got {parsed.type_name}")
        out.append(int(parsed.node_id))
    return out

@strawberry.input
class CreatePlanetInput:
    name: str
    climate: str = ""
    terrain: str = ""
    population: int | None = None

@strawberry.input
class CreateFilmInput:
    title: str
    episode_id: int | None = None
    opening_crawl: str = ""
    director: str = ""
    producers: list[str] = strawberry.field(default_factory=list)
    planet_ids: list[strawberry.ID] = strawberry.field(default_factory=list)

@strawberry.input
class CreateCharacterInput:
    name: str
    gender: str = ""
    birth_year: str = ""
    film_ids: list[strawberry.ID] = strawberry.field(default_factory=list)

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_planet(self, input: CreatePlanetInput) -> PlanetType:
        uc = CreatePlanet(planets=DjangoPlanetRepository())
        return uc.execute(**vars(input))

    @strawberry.mutation
    def create_film(self, input: CreateFilmInput) -> FilmType:
        uc = CreateFilm(films=DjangoFilmRepository(), planets=DjangoPlanetRepository())
        planet_ids = decode_ids("PlanetType", input.planet_ids)
        return uc.execute(
            title=input.title,
            episode_id=input.episode_id,
            opening_crawl=input.opening_crawl,
            director=input.director,
            producers=input.producers,
            planet_ids=planet_ids,
        )

    @strawberry.mutation
    def create_character(self, input: CreateCharacterInput) -> CharacterType:
        uc = CreateCharacter(characters=DjangoCharacterRepository(), films=DjangoFilmRepository())
        film_ids = decode_ids("FilmType", input.film_ids)
        return uc.execute(name=input.name, gender=input.gender, birth_year=input.birth_year, film_ids=film_ids)