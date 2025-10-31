# Generic Makefile for local dev

.PHONY: all lint test docker

all: lint test

lint:
	@echo "🔍 Running flake8 + isort + black..."
	flake8 src || true
	isort src --check-only || true
	black --check src || true

test:
	@echo "🧪 Running tests..."
	pytest -q || true

docker-build:
	docker build -t project .

docker-run:
	docker run --rm project

r-lint:
	@echo "🔍 Running R lintr..."
	Rscript -e 'lintr::lint_dir()'
