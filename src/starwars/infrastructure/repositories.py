from __future__ import annotations
from django.db import transaction
from starwars.models import Character, Film, Planet

class DjangoPlanetRepository:
    def create(self, *, name: str, climate: str = "", terrain: str = "", population: int | None = None) -> Planet:
        return Planet.objects.create(name=name, climate=climate, terrain=terrain, population=population)

    def get_many_by_ids(self, ids) -> list[Planet]:
        return list(Planet.objects.filter(id__in=list(ids)))

class DjangoFilmRepository:
    @transaction.atomic
    def create(
        self,
        *,
        title: str,
        episode_id: int | None = None,
        opening_crawl: str = "",
        director: str = "",
        producers: list[str] | None = None,
        planet_ids: list[int] | None = None,
    ) -> Film:
        film = Film.objects.create(
            title=title,
            episode_id=episode_id,
            opening_crawl=opening_crawl,
            director=director,
            producers=producers or [],
        )
        if planet_ids:
            film.planets.add(*Planet.objects.filter(id__in=planet_ids))
        return film

    def get_many_by_ids(self, ids) -> list[Film]:
        return list(Film.objects.filter(id__in=list(ids)))

class DjangoCharacterRepository:
    @transaction.atomic
    def create(self, *, name: str, gender: str = "", birth_year: str = "", film_ids: list[int] | None = None) -> Character:
        character = Character.objects.create(name=name, gender=gender, birth_year=birth_year)
        if film_ids:
            character.films.add(*Film.objects.filter(id__in=film_ids))
        return character