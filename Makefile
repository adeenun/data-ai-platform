.PHONY: up down restart logs format lint help init

# Default target
help:
	@echo "Available commands:"
	@echo "  make up      - Start all services in the background"
	@echo "  make down    - Stop and remove all containers, networks, and volumes"
	@echo "  make restart - Restart all services"
	@echo "  make logs    - Tail logs of all services"
	@echo "  make format  - Format Python code using black and isort"
	@echo "  make lint    - Lint Python code using flake8"
	@echo "  make init    - Initialize environment (e.g. create .env from .env.example)"

init:
	@if [ ! -f .env ]; then cp .env.example .env; echo "Created .env from .env.example"; else echo ".env already exists"; fi
	@mkdir -p airflow/dags airflow/logs airflow/plugins
	@mkdir -p monitoring/prometheus monitoring/grafana/provisioning

up:
	docker-compose up -d

down:
	docker-compose down -v

restart:
	docker-compose down
	docker-compose up -d

logs:
	docker-compose logs -f

format:
	black .
	isort .

lint:
	flake8 .
