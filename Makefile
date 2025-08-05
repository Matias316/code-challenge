# Install Python dependencies via poetry
install:
	poetry install

# lint
lint:
	poetry run ruff check src tests
	poetry run black --check src tests || true

# Optionally format with black
format:
	poetry run black src tests

# Build Docker images
build:
	docker compose -f docker/docker-compose.yml build

# Start Docker services
up:
	docker compose -f docker/docker-compose.yml up --build

# Stop Docker services
down:
	docker compose -f docker/docker-compose.yml down

# Run tests
test:
	poetry run pytest -v tests

# Use eval to build inside Minikube Docker
minikube-build:
	@echo "Starting Minikube (if not already running)..."
	@minikube status >/dev/null 2>&1 || minikube start
	@echo "Setting Docker env to Minikube..."
	eval $$(minikube docker-env) && docker build -f docker/Dockerfile -t codechallenge-api:latest .

# Apply all K8s manifests
minikube-deploy:
	kubectl apply -f infra/k8s/

# Delete all K8s resources
minikube-clean:
	kubectl delete -f infra/k8s/ || true

# Port forward FastAPI
port-api:
	kubectl port-forward svc/codechallenge-service 8000:80

# Port forward Swagger
port-swagger:
	@echo "Execute 'make port-api' - Swagger will be available at http://localhost:8000/docs"

# Port forward Flower
port-flower:
	kubectl port-forward svc/flower-service 5555:5555

# Port forward RabbitMQ UI
port-rabbitmq:
	kubectl port-forward svc/rabbitmq 15672:15672

# Port forward PostgreSQL
port-postgres:
	kubectl port-forward svc/postgres 5432:5432


