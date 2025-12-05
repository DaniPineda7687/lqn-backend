from __future__ import annotations

from django.db import models


class Planet(models.Model):
    name = models.CharField(max_length=150, unique=True, db_index=True)

    climate = models.CharField(max_length=150, blank=True, default="")
    terrain = models.CharField(max_length=150, blank=True, default="")
    population = models.BigIntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Film(models.Model):
    title = models.CharField(max_length=200, unique=True, db_index=True)
    episode_id = models.IntegerField(null=True, blank=True)

    opening_crawl = models.TextField(blank=True, default="")
    director = models.CharField(max_length=150, blank=True, default="")
    producers = models.JSONField(default=list, blank=True)

    release_date = models.DateField(null=True, blank=True)

    planets = models.ManyToManyField(Planet, related_name="films", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["title"]

    def __str__(self) -> str:
        return self.title


class Character(models.Model):
    name = models.CharField(max_length=150, unique=True, db_index=True)

    gender = models.CharField(max_length=50, blank=True, default="")
    birth_year = models.CharField(max_length=50, blank=True, default="")

    films = models.ManyToManyField(Film, related_name="characters", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name