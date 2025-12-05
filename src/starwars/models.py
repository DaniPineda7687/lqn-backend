from django.db import models

from .infrastructure.django_models import Character, Film, Planet

__all__ = ["Character", "Film", "Planet"]