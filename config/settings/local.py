"""Local Windows dev without Redis: in-memory cache, channel layer and eager Celery.

Run with: python manage.py runserver --settings=config.settings.local
Single process only (runserver). Switch back to config.settings.dev once Redis runs.
"""

from .dev import *  # noqa: F403

CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
CHANNEL_LAYERS = {"default": {"BACKEND": "channels.layers.InMemoryChannelLayer"}}
CELERY_TASK_ALWAYS_EAGER = True
