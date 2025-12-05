import pytest
from strawberry.exceptions import GraphQLError

from starwars.application.use_cases import CreateFilm
from starwars.infrastructure.repositories import DjangoFilmRepository, DjangoPlanetRepository
from starwars.models import Planet

pytestmark = pytest.mark.django_db

def test_create_film_rejects_missing_planet_ids():
    uc = CreateFilm(films=DjangoFilmRepository(), planets=DjangoPlanetRepository())
    with pytest.raises(GraphQLError):
        uc.execute(title="X", planet_ids=[999999])

def test_create_film_accepts_existing_planet_ids():
    p = Planet.objects.create(name="Hoth")
    uc = CreateFilm(films=DjangoFilmRepository(), planets=DjangoPlanetRepository())
    film = uc.execute(title="The Empire Strikes Back", planet_ids=[p.id])
    assert film.title == "The Empire Strikes Back"
    assert film.planets.count() == 1
    assert film.planets.first().name == "Hoth"