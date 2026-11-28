# Agent notes — Sailmates

Django/Pegasus 2026.8 app with Web Awesome public chrome (`templates/web/wa_base.html`), HTMX, Alpine, Vite.

## Run

```bash
make start-bg    # docker-compose.dev.yml: web, vite, postgres, mongo → http://localhost:8001/
make migrate
make bootstrap-dev-users
```

Dev users: `admin@sailmates.local` / `admin`, `dev@sailmates.local` / `dev`.

Huey Python + compose service are kept but the worker is not started in dev/prod. Tests force `immediate`. Mongo is on compose (`MONGODB_URL` / `apps.utils.mongo`); Postgres remains the Django ORM.

## UI

New public pages extend `web/wa_base.html`. Account pages use `templates/account/`. Prefer Web Awesome components over DaisyUI.

## Apps to keep using

- `apps.users`, `apps.web`, `apps.utils`
