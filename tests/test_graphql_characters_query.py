import json
import pytest
from tests.conftest import gql_post

pytestmark = pytest.mark.django_db

QUERY = """
query($name: String) {
  characters(first: 10, name: $name) {
    totalCount
    edges {
      node {
        name
        films(first: 10) {
          edges {
            node {
              title
              director
              producers
              openingCrawl
              planets(first: 10) { edges { node { name } } }
            }
          }
        }
      }
    }
  }
}
"""

def test_characters_filter_and_nested(gql_client):
    def run(q, v):
        return json.loads(gql_post(gql_client, q, v).content)

    create_planet = run(
        "mutation($input: CreatePlanetInput!){ createPlanet(input:$input){ id } }",
        {"input": {"name": "Naboo"}}
    )
    pid = create_planet["data"]["createPlanet"]["id"]

    create_film = run(
        """mutation($input: CreateFilmInput!){
            createFilm(input:$input){ id }
        }""",
        {"input": {
            "title": "The Phantom Menace",
            "director": "George Lucas",
            "producers": ["Rick McCallum"],
            "openingCrawl": "Turmoil has engulfed the Galactic Republic...",
            "planetIds": [pid],
        }}
    )
    fid = create_film["data"]["createFilm"]["id"]

    run(
        """mutation($input: CreateCharacterInput!){
            createCharacter(input:$input){ id }
        }""",
        {"input": {"name": "Qui-Gon Jinn", "filmIds": [fid]}}
    )

    res = run(QUERY, {"name": "qui"})
    assert "errors" not in res
    assert res["data"]["characters"]["totalCount"] == 1

    node = res["data"]["characters"]["edges"][0]["node"]
    assert node["name"] == "Qui-Gon Jinn"

    film = node["films"]["edges"][0]["node"]
    assert film["title"] == "The Phantom Menace"
    assert film["director"] == "George Lucas"
    assert "Rick McCallum" in film["producers"]

    planet = film["planets"]["edges"][0]["node"]
    assert planet["name"] == "Naboo"