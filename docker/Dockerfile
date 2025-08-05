FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y curl build-essential libpq-dev && rm -rf /var/lib/apt/lists/*

# Set workdir
WORKDIR /app

# Install Poetry
RUN curl -sSL https://install.python-poetry.org | python3 -
ENV PATH="/root/.local/bin:$PATH"

# Copy only dependency declarations first (for caching)
COPY pyproject.toml poetry.lock ./

# Copy source code
COPY src/ ./src/

# Disable virtualenv creation in Docker
RUN poetry config virtualenvs.create false \
 && poetry install --no-interaction --no-ansi

# Default command
CMD ["poetry", "run", "uvicorn", "codechallenge.main:app", "--host", "0.0.0.0", "--port", "8000", "--app-dir", "src"]
