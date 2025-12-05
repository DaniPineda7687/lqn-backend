import pytest
from django.test import Client

@pytest.fixture
def gql_client():
    return Client()

def gql_post(client: Client, query: str, variables: dict | None = None):
    payload = {"query": query, "variables": variables or {}}
    return client.post("/graphql/", data=payload, content_type="application/json")