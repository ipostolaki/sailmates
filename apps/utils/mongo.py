"""Shared PyMongo client for Django apps. Postgres remains the ORM database."""

from __future__ import annotations

from functools import lru_cache

from django.conf import settings
from pymongo import MongoClient
from pymongo.database import Database

# Fail fast when Mongo is unreachable (CI has no mongo service).
# Default pymongo serverSelectionTimeoutMS is 30s.
SERVER_SELECTION_TIMEOUT_MS = 2000


@lru_cache(maxsize=4)
def get_mongo_client(url: str | None = None) -> MongoClient:
    return MongoClient(
        url or settings.MONGODB_URL,
        serverSelectionTimeoutMS=SERVER_SELECTION_TIMEOUT_MS,
    )


def get_database(url: str | None = None, db_name: str | None = None) -> Database:
    return get_mongo_client(url)[db_name or settings.MONGODB_DB]
