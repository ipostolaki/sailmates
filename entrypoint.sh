#!/bin/bash
set -e

echo "Waiting for database..."
while ! /app/.venv/bin/python -c "import psycopg; psycopg.connect('${DATABASE_URL}')" 2>/dev/null; do
    sleep 1
done
echo "Database ready."

echo "Running migrations..."
/app/.venv/bin/python manage.py migrate --noinput

if [ "${SEED_DEV_USERS:-}" = "true" ] || [ "${SEED_DEV_USERS:-}" = "1" ]; then
  echo "Seeding dev users (SEED_DEV_USERS)..."
  /app/.venv/bin/python manage.py bootstrap_dev_users
fi

echo "Starting Gunicorn..."
exec /app/.venv/bin/gunicorn project.wsgi:application \
    --bind 0.0.0.0:8001 \
    --workers 3 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile -
