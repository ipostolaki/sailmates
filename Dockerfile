# Base stage with common dependencies
FROM python:3.14-slim AS base

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fsSL https://deb.nodesource.com/setup_22.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:$PATH"

WORKDIR /app

# Development stage
FROM base AS dev

# Install all dependencies including dev and prod
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --group dev --group prod

COPY package.json package-lock.json ./
RUN npm install

COPY . .

EXPOSE 8001 5173

CMD ["uv", "run", "manage.py", "runserver", "0.0.0.0:8001"]

# Production stage
FROM base AS prod

# Install only production dependencies. --no-dev matters: the dev group is installed by default.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --group prod

COPY package.json package-lock.json ./
RUN npm ci

COPY . .

# Build frontend assets
RUN npm run build

# Collect static files for WhiteNoise. Call the venv directly: `uv run` would re-sync the
# environment and reinstall the dev group excluded above.
RUN /app/.venv/bin/python manage.py collectstatic --noinput

COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

EXPOSE 8001

CMD ["./entrypoint.sh"]
