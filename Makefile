.PHONY: help install dev test lint format type-check security clean run pre-commit

help:  ## Mostrar este mensaje de ayuda
	@echo "Comandos disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

install:  ## Instalar dependencias
	pip install -r requirements.txt

dev:  ## Setup para desarrollo (instalar deps + pre-commit)
	pip install -r requirements.txt
	pre-commit install

test:  ## Ejecutar tests
	pytest

test-cov:  ## Ejecutar tests con cobertura
	pytest --cov=app --cov-report=html --cov-report=term

lint:  ## Ejecutar linter (ruff)
	ruff check .

lint-fix:  ## Ejecutar linter y auto-fix
	ruff check . --fix

format:  ## Formatear código
	ruff format .

type-check:  ## Type checking con mypy
	mypy app/ --ignore-missing-imports

security:  ## Security scan con bandit
	bandit -r app/

pre-commit:  ## Ejecutar pre-commit hooks
	pre-commit run --all-files

check-all: lint type-check test  ## Ejecutar todos los checks (lint, type-check, test)

run:  ## Ejecutar servidor de desarrollo
	uvicorn app.main:app --reload

clean:  ## Limpiar archivos generados
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.db" -delete
	rm -rf .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage

docker-build:  ## Build Docker image
	docker build -t taller-ia-api .

docker-run:  ## Run Docker container
	docker run -p 8000:8000 taller-ia-api

.DEFAULT_GOAL := help
