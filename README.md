# Sailmates

Boilerplate for a Django project with WebSocket support (Django Channels). It is infrastructure and base code only — no domain logic.

Based on SaaS Pegasus 2026.8 with Web Awesome chrome, Vite, and Huey.

## Stack

- Python 3.14, Django, allauth, HTMX, Alpine, Tailwind 4, DaisyUI (legacy), Web Awesome
- Postgres (Django ORM), Mongo (document store via PyMongo), Redis cache in production. Huey is in the tree but the worker is not started.
- Vite + django-vite, optional Caddy in production compose

## Commands

```bash
make            # list targets
make init       # first-time: env, docker, migrate, npm
make start-bg   # Docker dev stack, detached → http://localhost:8001/
make start      # same stack, foreground (logs in the terminal)
make dev        # host Django + Vite (not Docker)
make test       # Django tests
```

`start-bg` is the usual Docker-dev stack; `dev` is native Django+Vite on the host.

- **`make start-bg`** — `docker-compose.dev.yml`, detached. Starts web, vite, Postgres (`db`), and mongo. Huey is defined but not started unless you pass `--profile huey`. No rebuild flag. App: http://localhost:8001/
- **`make start`** — same services as `start-bg`, but attached (logs in the terminal).
- **`make dev`** — not Docker; runs `./scripts/dev.sh`. Host Django (`uv run manage.py runserver`, port 8000) and `npm run dev` (port 5173), attached; Ctrl-C kills both. Django templates load JS and CSS from Vite’s dev server, so npm is required for hot reload without a rebuild. Does not start Postgres, Mongo, or Huey — run `make start-bg` first if you want those.

Dev logins (after `make bootstrap-dev-users`): `admin@sailmates.local` / `admin` and `dev@sailmates.local` / `dev`.

See [README-pegasus.md](README-pegasus.md) for upstream Pegasus notes.
