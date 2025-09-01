# Pet Adoption Centre CLI

A command-line interface for managing a pet adoption centre using SQLAlchemy ORM.

## Setup

1. Install dependencies:
```bash
pipenv install
```

2. Activate virtual environment:
```bash
pipenv shell
```

## Usage

Run the CLI application:
```bash
python main.py --help
```

### Available Commands

- `python main.py add-pet` - Add a new pet
- `python main.py list-pets` - List available pets
- `python main.py add-adopter` - Register a new adopter
- `python main.py adopt-pet` - Process an adoption
- `python main.py list-adoptions` - View completed adoptions

## Database Schema

- **Pets**: Store pet information (name, species, breed, age)
- **Adopters**: Store adopter information (name, email, phone)
- **Adoptions**: Track adoption relationships and dates