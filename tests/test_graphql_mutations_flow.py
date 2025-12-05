import json
import pytest
from tests.conftest import gql_post

pytestmark = pytest.mark.django_db

CREATE_PLANET = """
mutation($input: CreatePlanetInput!) {
  createPlanet(input: $input) { id name }
}
"""

CREATE_FILM = """
mutation($input: CreateFilmInput!) {
  createFilm(input: $input) {
    id
    title
    director
    producers
    planets(first: 10) { edges { node { id name } } }
  }
}
"""

CREATE_CHARACTER = """
mutation($input: CreateCharacterInput!) {
  createCharacter(input: $input) {
    id
    name
    films(first: 10) { edges { node { id title } } }
  }
}
"""

def test_mutations_flow_create_all(gql_client):

    r = gql_post(gql_client, CREATE_PLANET, {"input": {"name": "Tatooine"}})
    data = json.loads(r.content)
    assert "errors" not in data
    planet_id = data["data"]["createPlanet"]["id"]
    assert data["data"]["createPlanet"]["name"] == "Tatooine"

    r = gql_post(gql_client, CREATE_FILM, {
        "input": {
            "title": "A New Hope",
            "director": "George Lucas",
            "producers": ["Gary Kurtz"],
            "planetIds": [planet_id],
        }
    })
    data = json.loads(r.content)
    assert "errors" not in data
    film_id = data["data"]["createFilm"]["id"]
    planets = data["data"]["createFilm"]["planets"]["edges"]
    assert len(planets) == 1
    assert planets[0]["node"]["name"] == "Tatooine"

    r = gql_post(gql_client, CREATE_CHARACTER, {
        "input": {
            "name": "Luke Skywalker",
            "filmIds": [film_id],
        }
    })
    data = json.loads(r.content)
    assert "errors" not in data
    assert data["data"]["createCharacter"]["name"] == "Luke Skywalker"
    films = data["data"]["createCharacter"]["films"]["edges"]
    assert len(films) == 1
    assert films[0]["node"]["title"] == "A New Hope"