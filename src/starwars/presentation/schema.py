from __future__ import annotations

from typing import Iterable
import strawberry
import strawberry_django
from strawberry_django.relay import DjangoListConnection

from starwars.models import Character
from .types import CharacterType
from .mutations import Mutation


@strawberry.type
class Query:
    @strawberry_django.connection(DjangoListConnection[CharacterType])
    def characters(self, name: str | None = None) -> Iterable[Character]:
        qs = Character.objects.all()
        if name:
            qs = qs.filter(name__icontains=name)
        return qs


schema = strawberry.Schema(query=Query, mutation=Mutation)