#!/usr/bin/env bash
# Sandbox web entrypoint: migrate Postgres, seed users, run Django.
set -euo pipefail

echo "Waiting for Postgres..."
while ! /app/.venv/bin/python -c "import psycopg; psycopg.connect('${DATABASE_URL}')" 2>/dev/null; do
  sleep 1
done
echo "Postgres ready."

echo "Running migrations..."
uv run manage.py migrate --noinput

echo "Seeding dev users (gated by DEBUG / SEED_DEV_USERS)..."
uv run manage.py bootstrap_dev_users

echo "Starting Django development server on 0.0.0.0:8000..."
exec uv run python manage.py runserver 0.0.0.0:8000
