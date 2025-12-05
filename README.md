# LQN Backend Challenge — Django + GraphQL (Relay) + Postgres

Backend en Django con API GraphQL usando Relay connections. Se levanta con Docker Compose (app + Postgres).

---

## Requisitos
- Docker + Docker Compose

---

## Quick start

1) Clonar el repo

2) Crear variables de entorno
cp .env.example .env

3) Levantar el stack
docker compose up --build

- App: http://localhost:8000/
- GraphQL: http://localhost:8000/graphql/

Nota: Postgres usa un volumen (pgdata), por lo que los datos persisten entre reinicios.

---

## Correr tests

docker compose run --rm web bash -lc "cd /app && pytest"

## Ejemplos GraphQL

### 1) Query: listar personajes (Relay connection)
query {
  characters(first: 10) {
    totalCount
    edges {
      node {
        id
        name
      }
    }
  }
}

### 2) Query: filtrar personajes por nombre (icontains)
query {
  characters(first: 10, name: "lu") {
    totalCount
    edges {
      node {
        id
        name
      }
    }
  }
}

### 3) Query: anidado (characters -> films -> planets)
query {
  characters(first: 10) {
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
              planets(first: 10) {
                edges {
                  node { name }
                }
              }
            }
          }
        }
      }
    }
  }
}

---

## Ejemplos: Mutations (crear y relacionar)

### 1) Crear planeta
mutation {
  createPlanet(input: { name: "Tatooine" }) {
    id
    name
  }
}

### 2) Crear película y asociarle planetas (usa planetIds)
mutation {
  createFilm(input: {
    title: "A New Hope",
    director: "George Lucas",
    producers: ["Gary Kurtz"],
    openingCrawl: "It is a period of civil war...",
    planetIds: ["<PLANET_GLOBAL_ID>"]
  }) {
    id
    title
    planets(first: 10) {
      edges { node { id name } }
    }
  }
}

### 3) Crear personaje y asociarlo a películas (usa filmIds)
mutation {
  createCharacter(input: {
    name: "Luke Skywalker",
    filmIds: ["<FILM_GLOBAL_ID>"]
  }) {
    id
    name
    films(first: 10) {
      edges { node { id title } }
    }
  }
}

---

