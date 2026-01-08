# Run unit tests
test:
    uv run --extra dev pytest

# Run unit tests with coverage report
test-cov:
    uv run --extra dev pytest --cov=rython --cov-report=term-missing

# Lint code using Ruff
lint:
    uv run --extra dev ruff check .

# Format code using Ruff
format:
    uv run --extra dev ruff format .

# Run static type checking
typecheck:
    uv run --extra dev ty check

# Run all checks
check: format lint typecheck test
