# Code Challenge

## 📌 Overview

This project is a FastAPI-based microservice designed to fetch and serve event plans sourced from an external XML provider. It features a RESTful /search endpoint that allows querying for available plans stored in a PostgreSQL database.

A background synchronization task runs periodically to keep data fresh. This task is scheduled using Celery Beat, pushed to a RabbitMQ broker, and processed by a Celery Worker, which parses and syncs the remote XML data into the database. This ensures the exposed data is consistent with the upstream provider while decoupling sync logic from the main application.

## 🔄  How It Works

- The main endpoint /search lets users query events using filters like start_at and end_at (ISO 8601 format).
- Event data is fetched from an external provider API (to be provided).
- A background sync task runs periodically to refresh the data stored in a PostgreSQL database.
- This periodic job is scheduled using Celery Beat.
- Celery Beat sends scheduled tasks to RabbitMQ, acting as a message broker.
- A Celery Worker pulls these tasks and executes the sync logic, which fetches data and updates the PostgreSQL database.

This asynchronous processing ensures that the API remains fast and responsive while managing heavy sync workloads behind the scenes.

## 🧱 Architecture Overview

![Architecture Diagram](docs/architecture_diagram.png)

## ⚙️ Prerequisites

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Poetry](https://python-poetry.org/docs/) ^1.8.4
- Python ^3.11
- Minikube (optional)
- kubectl (optional)


## 🚀 Setup & Installation

### ✅ Environment Variables (.env)

Example `.env` file:

```env
# PostgreSQL (used in Docker)
POSTGRES_USER=user
POSTGRES_PASSWORD=pass
POSTGRES_DB=codechallengedb
POSTGRES_HOST=db
POSTGRES_PORT=5432

# SQLite fallback (used locally when no DB_URL is defined)
USE_SQLITE=true
SQLITE_DB_PATH=./dev.db

# Log level - Set to INFO or WARN for production 
LOG_LEVEL=DEBUG

# External provider settings 
PROVIDER_URL=<provider_url>
PROVIDER_MAX_RETRIES=3
PROVIDER_RETRY_DELAY=2
PROVIDER_HTTP_TIMEOUT=10

# Celery + RabbitMQ settings
CELERY_BROKER_URL=pyamqp://guest@rabbitmq//
CELERY_TASK_SCHEDULE_SECONDS=300
```

### 🚀 Starting the App (Docker)

```bash
make install     # Installs dependencies
make up          # Starts services (API, RabbitMQ, PostgreSQL, Flower)
```

### 🧪 Running Tests
```bash
make test
```

## 🚀 Deploying to Kubernetes (Minikube)
This project includes Kubernetes manifests to run all services (API, Celery, Flower, RabbitMQ, PostgreSQL) in a local Minikube cluster.

### 📦 Building Docker Image for Minikube
```bash
eval $(minikube docker-env)
docker build -f docker/Dockerfile -t codechallenge-api:latest .
```
This command builds the image inside Minikube’s Docker daemon so it can be used in pods.

### 📂 Apply Kubernetes Manifests

Apply all manifests in the infra/k8s/ directory

```bash
kubectl apply -f infra/k8s/
```

### 📂 Access Services via Port-Forwarding

| Service     | Command                                                                               | URL                                                      |
| ----------- | ------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| FastAPI     | `kubectl port-forward svc/codechallenge-service 8000:80`                              | [http://localhost:8000](http://localhost:8000)           |
| Swagger UI  | See FastAPI                                                                           | [http://localhost:8000/docs](http://localhost:8000/docs) |
| Flower      | `kubectl port-forward svc/flower-service 5555:5555`                                   | [http://localhost:5555](http://localhost:5555)           |
| RabbitMQ UI | `kubectl port-forward svc/rabbitmq-service 15672:15672`                               | [http://localhost:15672](http://localhost:15672)         |
| PostgreSQL  | `kubectl port-forward svc/postgres-service 5432:5432` (connect using psql/GUI client) | `localhost:5432`                                         |

### Notes
- Default RabbitMQ credentials: guest / guest
- PostgreSQL credentials are managed in Secret, injected into pods as env vars.
- Flower may take a few seconds to detect Celery workers and tasks after startup.
- You can inspect logs via kubectl logs -f deployment/codechallenge-deployment.


## 📁 Project Structure

```bash
project/
├── .github/                # Github wokflows
├── docker/                 # Container setup
├── docs/                   # Documentation related files
├── infra/                  # Infrastructure files
│   └── k8s/                # Kubernetes files
├── migrations/             # Alembic migrations
├── src/
│   └── codechallenge/
│       ├── api/             # FastAPI routes
│       ├── core/            # Configuration, DB, logging
│       ├── examples/        # XML responses samples
│       ├── models/          # SQLAlchemy models
│       ├── schemas/         # Pydantic schemas
│       ├── services/        # Business logic and data sync
│       ├── tasks/           # Celery tasks
│       ├── utils/           # Reusable helpers (e.g. XML, HTTP)
│       └── main.py          # App entrypoint
├── tests/                   
│   └── test_models/         # Data model entities related tests
│   └── test_services/       # Services and integration tests
│   └── test_utils/          # Resiliency tests
├── Makefile                 # Dev commands
├── .env                     # Environment variables
└── pyproject.toml           # Poetry dependencies
```

## 💻 Makefile Commands

| Command                   | Description                                     |
|---------------------------|-------------------------------------------------|
| `make install`            | Install Python dependencies via poetry          |
| `make build`              | Build Docker images                             |
| `make up`                 | Start all services via Docker Compose           |
| `make down`               | Stop all services via Docker Compose            |
| `make test`               | Run all tests with pytest                       |
| `make lint`               | Run flake8 and black checks                     |
| `make format`             | Format to black format                          |
| `make minikube-build`     | Use eval to build inside Minikube Docker        |
| `make minikube-deploy`    | Apply all K8s manifests                         |
| `make minikube-clean`     | Delete all K8s resources                        |
| `make port-api`           | Port forward FastAPI                            |
| `make port-swagger`       | Port forward Swagger                            |
| `make port-flower`        | Port forward Flower                             |
| `make port-rabbitmq`      | Port forward RabbitMQ                           |
| `make port-postgres`      | Port forward Postgres                           |


## 🌐 URLs

| Service            | URL                                                    | Notes                                                                                            |
|--------------------|--------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| API Docs (Swagger) | http://localhost:8000/docs                             | Auto-generated docs                                                                              |
| OpenAPI JSON       | http://localhost:8000/openapi.json                     | Schema spec                                                                                      |
| Application API    | http://localhost:8000/search                           | Requires query params: `starts_at` and `ends_at` in **ISO 8601** (e.g. `2025-01-01T00:00:00Z`)   |
| Flower UI          | http://localhost:5555                                  | Monitor Celery tasks                                                                             |
| RabbitMQ UI        | http://localhost:15672                                 | Monitor RabbitMQ resources                                                                       |
| PostgreSQL         | `postgres://user:pass@db:5432/codechallengedb`         | Connect with `psql`, pgAdmin, or DBeaver                                                         |
---

## 🛠️  Design & Implementation Notes

- **FastAPI** is used to expose a REST API to query synced plans.
- **PostgreSQL** is the main database for storing base plans, plans, and zones.
- **Celery + RabbitMQ** are used to schedule automatic background syncs of XML data.
- **SQLAlchemy** handles ORM mappings.
- **Pydantic** for request/response validation.
- **ET (ElementTree)** parses incoming XML from the provider.
- **Logging** is configured via a custom module, with dynamic log level support.
- **Tests** are written using `pytest` and mock external dependencies like HTTP calls.


## 📈 Future Improvements / Next Steps

### Deployment & Infrastructure

- Production-Grade Container Registry:
Currently, the app image is built and pushed to Minikube’s local registry via GitHub Actions. For production readiness, consider using a robust registry such as JFrog Artifactory, Google Artifact Registry, or AWS ECR depending on your cloud provider.

<code style="color : Darkorange">Required for production deployments.</code>

- GitHub Actions Workflow Permissions:
The current GitHub Actions workflow cannot be executed due to repo permissions. Gaining appropriate access to automate CI/CD pipelines is crucial for efficient development and deployment cycles.

<code style="color : Darkorange">Required for automated workflows.</code>

- Managed Services for Postgres and RabbitMQ:
Right now, Postgres and RabbitMQ run as Kubernetes pods. For better reliability, scalability, and maintenance ease, migrating to managed cloud services (like AWS RDS or Google Cloud SQL and managed RabbitMQ services) is recommended.

<code style="color : Green">Recommended for production scalability.</code>


### Scalability & Performance
- Load & Stress Testing:
Use tools like Locust to perform stress tests and identify bottlenecks. Possible improvements include separating read and write databases to distribute load effectively.

<code style="color : Blue">Important before scaling.</code>


- Async & Pagination in API:
If the number of plans grows large, implement pagination and asynchronous I/O to improve API responsiveness and reduce load times.

<code style="color : Green">Recommended for handling large datasets.</code>



### Security
- Secrets Management:
Kubernetes Secrets are base64-encoded but not encrypted. Integrate a robust secrets manager like HashiCorp Vault or a cloud secret manager for enhanced security of sensitive data.

<code style="color : Darkorange">Required for secure production.</code>


- Endpoint Protection:
Implement HTTPS for encrypted traffic, along with API keys and JWT-based authentication to secure API endpoints.

<code style="color : red">Critical for production readiness.</code>


### Observability & Monitoring
Telemetry & Metrics:
Integrate Prometheus and Grafana (via Helm charts) to monitor application metrics. Use OpenTelemetry for vendor-agnostic tracing and observability to detect performance issues early.

<code style="color : Green">Recommended for production monitoring.</code>

