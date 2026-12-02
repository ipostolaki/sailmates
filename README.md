# Sailmates

Sailmates is a sailing-trips booking platform. Crew browse trips that fit them — destination, dates, skipper, boat — and book a berth. Skippers publish those trips and keep cabin availability in step with the boat’s deck layout, so each cabin can be opened, held, or sold independently.

Booking is cabin-aware: on the reserve step, crew see the same deck plan the skipper uses, pick a cabin that is actually free, and know which space they are reserving.

The app is Django with Web Awesome chrome, Vite, and Huey (defined, not started by default).

## Stack

- Python 3.14, Django, allauth, HTMX, Tailwind 4, Web Awesome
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

## How it works

Django renders templates. Vite builds JS/CSS. WhiteNoise serves collected static files in production. Optional Caddy terminates TLS in the prod compose file. There is no default `docker-compose.yml` — use Make or `-f` explicitly.

```
Dev:     browser → Django runserver :8001 (HTML) + Vite :5173 (assets / HMR)
Prod:    browser → Caddy :443 → Gunicorn :8001 → WhiteNoise
```

### Hot reload

Dev hot reload is **Vite HMR**. `django-browser-reload` is unused.

Templates include `{% vite_hmr_client %}`. The browser opens a WebSocket to Vite (`ws://localhost:5173/hmr` in `vite.config.ts`).

- **CSS / JS** (`assets/`): in-place HMR when possible (CSS often without a full refresh).
- **HTML** (`templates/`): Vite plugin `djangoTemplatesFullReload` watches templates and sends a pathless `full-reload`. Do not pass a `.html` filesystem path in that event — Vite’s client only reloads those when they match `location.pathname`, which Django URLs never do.
- Bind-mounts use polling (`usePolling: true`) so template watches work in Docker.

`django-vite` switches on `DEBUG` / `DJANGO_VITE_DEV_MODE`: live Vite URLs in development, hashed files under `static/` in production.

**`vite_proxy`:** forwards `/static/` (and the HMR WebSocket) to the Vite container when you hit Django directly (`http://localhost:8001`) with no reverse-proxy path split. Dev compose has no Caddy; this is the usual path. The HMR WebSocket hop uses Django Channels (`ViteWebSocketProxy`); HTTP `/static/` is a normal Django view. Channels is not used for app-domain WebSockets. Native `make dev` talks to Vite on `:5173` and skips this proxy.

### Docker

| File | Role | Services |
|------|------|----------|
| `docker-compose.dev.yml` | Local lab (`make start-bg`) | `web` (`runserver --nostatic` :8001), `vite` :5173, Postgres 17 (host **5433**), Mongo 7 (host **27017**). No Redis. Huey behind `--profile huey`. |
| `docker-compose.prod.yml` | Dedicated instance only (`make start-prod`) | Caddy `:80`/`:443` → `web:8001` (Gunicorn), Postgres, Redis, Mongo. Huey defined, not started unless `--profile huey`. Binds host 80/443 — do not run next to another TLS edge. |
| `docker-compose.sandbox.yml` | Cloud agents (`make start-sandbox-bg`) | Same as lab-dev **without** Huey. Ports default `:8000` / `:5173`. `HUEY_STORAGE=immediate`. Seeds `admin@` / `dev@` and auto-logs in (`SEED_DEV_USERS`, `AUTO_LOGIN_DEV_USER`). |

`--nostatic` on the dev web command keeps Django’s static handler from fighting WhiteNoise; CSS/JS come from Vite.

**Rebuild the image** for `pyproject.toml` / `uv.lock`, `package.json` / lockfile, or Dockerfile changes. Python under `apps/`/`project/`, templates, and `assets/` do not need a rebuild (bind-mounted; Django autoreload + Vite HMR).

**Sandbox auto-login:** `AutoLoginDevUserMiddleware` signs in `AUTO_LOGIN_DEV_USER` when `DEBUG` or `SEED_DEV_USERS` is on. Logout sets a suppress cookie; `/users/dev-auto-login/` turns it back on. Unset on production. Sandbox compose enables it; local `docker-compose.dev.yml` does not.

### Background tasks (Huey)

[Huey](https://huey.readthedocs.io/) is wired (`HUEY_STORAGE=postgres` or `immediate`). Compose defines a `huey` service but **does not start it** unless you pass `--profile huey`. Tests always force `immediate` (in-process, no worker, no Huey tables). Sandbox is `immediate` too — do not run `create_huey_tables` there.

Native helpers: `make run-huey`, `make create-huey-tables` (after migrate). Staff can inspect the queue from Django admin when the worker is running.

### Databases

- **Postgres 17** — Django ORM. In-compose hostname `db:5432`. Host maps **5433** in dev (avoids a local 5432), **5432** in prod.
- **Mongo 7** — document store via `apps.utils.mongo` (`MONGODB_URL`, `MONGODB_DB=sailmates`). Host **27017** in dev.
- **Redis** — production Django cache only (`DEBUG=False`). Dev uses `DummyCache`; no Redis service in dev/sandbox compose.

### Static files

| Path | Role |
|------|------|
| `assets/` | Source JS/CSS you edit |
| `static/` | Vite build output (`STATICFILES_DIRS`) |
| `static_root/` | `collectstatic` output (`STATIC_ROOT`); WhiteNoise in prod |

Dev: Vite serves `assets/` from memory. Prod image: `npm run build` → `static/`, then `collectstatic` → `static_root/`. Env-only changes: `docker compose -f docker-compose.prod.yml restart web`. Migrations run at container start.

### Testing and CI

`.github/workflows/tests.yml` (PRs and `main`):

| Job | What |
|-----|------|
| **code-style** | pre-commit (ruff check + format), Python 3.14 |
| **tests** | `uv sync --frozen` → `npm ci` + `npm run build` → `manage.py test`. Postgres 17. Redis is started but unused when `DEBUG=True`. No Mongo service. `HUEY_STORAGE=immediate`. |

`.github/workflows/build_frontend.yml` — Node 24, `npm run build` + `npm run type-check`.

Local: `make test` (needs Postgres; Redis optional with default `DEBUG=True`). Python mypy is not a CI/pre-commit gate (`uv run mypy .` still works). Node `>=20.19`.
