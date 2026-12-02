---
tags:
  - meta
aliases:
  - General
---

# General

Sailmates is a Django application with Web Awesome public UI, HTMX, and Vite. This wiki holds project notes that are not tied to a single feature or runbook.

Open the `wiki/` folder as an Obsidian vault. Start from [[Home]].

## Where to look

| Resource | Purpose |
|----------|---------|
| [README.md](../README.md) | Stack, Make targets, Docker, hot reload, tests |
| [AGENTS.md](../AGENTS.md) | Short notes for coding agents (run, UI, apps) |

## Core apps

- `apps.users` — accounts and auth
- `apps.web` — public site and landing
- `apps.utils` — shared helpers (e.g. Mongo)

## Local dev (quick)

```bash
make start-bg
make migrate
make bootstrap-dev-users
```

App: http://localhost:8001/ — dev users `admin@sailmates.local` / `admin`, `dev@sailmates.local` / `dev`.

## Notes

- [[Home]] — vault map
- [[project-naming|Project naming]] — name and domain candidates
- [[trips|Trips]] — trip concepts
