# Test Instructions

## Running Tests

Always use pipenv to run tests to ensure dependencies are available:

```bash
# Activate virtual environment
pipenv shell

# Run tests with unittest
pipenv run python -m unittest discover tests -v

# Run tests with pytest (recommended)
pipenv run pytest tests/ -v
```

## Test Coverage

- **Model Tests**: Pet creation, Adopter creation, Adoption process
- **CLI Tests**: Add pet command, CLI help, List pets

All 6 tests pass successfully.