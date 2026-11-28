include custom.mk

# Dev clone default: docker-compose.dev.yml (web + vite + db + mongo). Huey is defined, not started.
# Production: docker-compose.prod.yml (web + Caddy + db + redis + mongo). Huey is defined, not started.
# Cloud agent sandboxes use docker-compose.sandbox.yml (no Huey worker).
# Bare `docker compose` finds no default file (no docker-compose.yml) — use Make or -f explicitly.
COMPOSE_DEV = docker compose -f docker-compose.dev.yml
COMPOSE_PROD = docker compose -f docker-compose.prod.yml
COMPOSE_SANDBOX = docker compose -f docker-compose.sandbox.yml

setup-env:
	@[ ! -f ./.env ] && cp ./.env.example ./.env || echo ".env file already exists."

start: ## Start dev docker containers (foreground)
	@echo "Starting dev docker containers (docker-compose.dev.yml)"
	@$(COMPOSE_DEV) up

stop: ## Stop dev containers
	@$(COMPOSE_DEV) down

restart: stop start ## Restart dev containers

start-bg:  ## Run dev containers in the background
	@$(COMPOSE_DEV) up -d

start-sandbox: ## Start sandbox docker containers (foreground; cloud agents)
	@echo "Starting sandbox docker containers (docker-compose.sandbox.yml)"
	@chmod +x scripts/entrypoint-sandbox.sh
	@$(COMPOSE_SANDBOX) up --build

start-sandbox-bg: ## Run sandbox containers in the background
	@echo "Starting sandbox docker containers in background (docker-compose.sandbox.yml)"
	@chmod +x scripts/entrypoint-sandbox.sh
	@$(COMPOSE_SANDBOX) up -d --build

stop-sandbox: ## Stop sandbox containers
	@$(COMPOSE_SANDBOX) down

start-prod: ## Start production containers (foreground) — dedicated Instance only
	@echo "Starting production containers (docker-compose.prod.yml)"
	@$(COMPOSE_PROD) up

start-prod-bg: ## Run production containers in the background (dedicated Instance only)
	@$(COMPOSE_PROD) up -d

stop-prod: ## Stop production containers
	@$(COMPOSE_PROD) down

dev: ## Start Django and npm dev servers
	@./scripts/dev.sh

django: ## Run Django dev server
	@uv run manage.py runserver

run-huey: ## Start Huey worker (set HUEY_STORAGE=postgres; needs Huey tables)
	@HUEY_STORAGE=postgres uv run python manage.py run_huey

create-huey-tables: ## Create Huey Postgres tables (idempotent)
	@HUEY_STORAGE=postgres uv run python manage.py create_huey_tables

manage: ## Run any manage.py command. E.g. `make manage ARGS='createsuperuser'`
	@uv run manage.py ${ARGS}

migrations: ## Create DB migrations in the container
	@uv run manage.py makemigrations

migrate: ## Run DB migrations (waits for dev compose db)
	@echo "Waiting for database to be ready..."
	@until $(COMPOSE_DEV) exec db pg_isready -d project -U postgres >/dev/null 2>&1; do echo "Database not ready, waiting..."; sleep 2; done
	@echo "Database is ready, running migrations..."
	@uv run manage.py migrate

shell: ## Get a Django shell
	@uv run manage.py shell

dbshell: ## Get a Database shell (dev compose db)
	@$(COMPOSE_DEV) exec db psql -U postgres project

mongosh: ## Mongo shell (dev compose mongo)
	@$(COMPOSE_DEV) exec mongo mongosh sailmates

test: ## Run Django tests
	@uv run manage.py test ${ARGS}

init: setup-env start-bg migrations migrate bootstrap-dev-users npm-install-all  ## Bootstrap: dev containers + DB + npm (first-time setup)
	@echo ""
	@echo "✅ Project setup complete!"
	@echo "   Docker dev: make start-bg  (or: docker compose -f docker-compose.dev.yml up -d)"
	@echo "   Native dev: make dev       (Django + Vite on host, no Docker)"
	@echo "   Dev logins: admin@sailmates.local / admin  and  dev@sailmates.local / dev"

bootstrap-dev-users: ## Create/update default admin@ and dev@ accounts (idempotent; DEBUG or SEED_DEV_USERS)
	@uv run manage.py bootstrap_dev_users

uv: ## Run a uv command
	@uv $(filter-out $@,$(MAKECMDGOALS))

uv-sync: ## Sync dependencies
	@uv sync --frozen

ruff-format: ## Runs ruff formatter on the codebase
	@uv run ruff format .

ruff-lint:  ## Runs ruff linter on the codebase
	@uv run ruff check --fix .

ruff: ruff-format ruff-lint ## Formatting and linting using Ruff

type-check: ## [DEPRECATED] Python mypy — disabled; not run in CI or pre-commit
	@echo "Python mypy type-check is disabled (deprecated). Optional local run: uv run mypy ."

npm-install-all: ## Install npm deps from lockfile
	@if [ -f package-lock.json ]; then npm ci --no-audit --no-fund; else npm install --no-audit --no-fund; fi

npm-install: ## Runs npm install (optionally accepting package names)
	@npm install $(filter-out $@,$(MAKECMDGOALS))
	@if $(COMPOSE_DEV) ps --status running --services vite 2>/dev/null | grep -q vite; then \
		echo "Syncing npm packages in Vite dev container…"; \
		$(COMPOSE_DEV) exec -T vite npm install $(filter-out $@,$(MAKECMDGOALS)); \
	fi

npm-uninstall: ## Runs npm uninstall (takes package name(s))
	@npm uninstall $(filter-out $@,$(MAKECMDGOALS))

npm-build: ## Runs npm build (for production assets)
	@npm run build

npm-dev: ## Runs npm dev
	@npm run dev

npm-type-check: ## Runs the type checker on the front end TypeScript code
	@npm run type-check

upgrade: migrations migrate npm-install npm-dev  ## Run after a Pegasus upgrade to update requirements, migrate the database, and rebuild the front end

.PHONY: help
.DEFAULT_GOAL := help

help:
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

# catch-all for any undefined targets - this prevents error messages
# when running things like make npm-install <package>
%:
	@:
