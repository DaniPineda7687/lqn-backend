from __future__ import annotations

import strawberry
import strawberry_django
from strawberry import auto, relay
from strawberry_django.relay import DjangoListConnection

from starwars.models import Character, Film, Planet


@strawberry_django.type(Planet)
class PlanetType(relay.Node):
    id: relay.NodeID[int]
    name: auto


@strawberry_django.type(Film)
class FilmType(relay.Node):
    id: relay.NodeID[int]
    title: auto
    opening_crawl: auto
    director: auto

    @strawberry.field
    def producers(self) -> list[str]:
        return list(self.producers or [])

    planets: DjangoListConnection[PlanetType] = strawberry_django.connection()


@strawberry_django.type(Character)
class CharacterType(relay.Node):
    id: relay.NodeID[int]
    name: auto

    films: DjangoListConnection[FilmType] = strawberry_django.connection()