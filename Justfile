set shell := ["bash", "-eu", "-o", "pipefail", "-c"]

fmt:
	ruff format .

fmt-check:
	ruff format --check .

lint:
	ruff check .

lint-fix:
	ruff check --fix .

test:
	pytest -q

test-cov:
	pytest -q --cov=slack2md --cov-report=term-missing

type:
	mypy

check: lint fmt-check test type

fix: fmt lint-fix type test-cov test
