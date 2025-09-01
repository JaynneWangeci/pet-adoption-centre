import click
from pet_adoption.models import Session, Pet, Adopter, Adoption
from datetime import datetime

@click.group()
def cli():
    """Pet Adoption Centre Management System"""
    pass

@cli.command()
@click.option('--name', prompt='Pet name', help='Name of the pet')
@click.option('--species', prompt='Species', help='Species of the pet')
@click.option('--breed', prompt='Breed', help='Breed of the pet')
@click.option('--age', prompt='Age', type=int, help='Age of the pet')
def add_pet(name, species, breed, age):
    """Add a new pet to the adoption centre"""
    session = Session()
    pet = Pet(name=name, species=species, breed=breed, age=age)
    session.add(pet)
    session.commit()
    click.echo(f"Added {name} to the adoption centre!")
    session.close()

@cli.command()
def list_pets():
    """List all available pets"""
    session = Session()
    pets = session.query(Pet).filter_by(is_adopted=False).all()
    
    if not pets:
        click.echo("No pets available for adoption.")
        return
    
    pets_data = [(pet.id, pet.name, pet.species, pet.breed, pet.age) for pet in pets]
    
    click.echo("\nAvailable Pets:")
    click.echo("-" * 50)
    for pet_id, name, species, breed, age in pets_data:
        click.echo(f"ID: {pet_id} | {name} ({species}, {breed}) - {age} years old")
    session.close()

@cli.command()
@click.option('--name', prompt='Adopter name', help='Name of the adopter')
@click.option('--email', prompt='Email', help='Email of the adopter')
@click.option('--phone', prompt='Phone', help='Phone number of the adopter')
def add_adopter(name, email, phone):
    """Register a new adopter"""
    session = Session()
    adopter = Adopter(name=name, email=email, phone=phone)
    session.add(adopter)
    session.commit()
    click.echo(f"Registered {name} as an adopter!")
    session.close()

@cli.command()
@click.option('--pet-id', prompt='Pet ID', type=int, help='ID of the pet to adopt')
@click.option('--adopter-id', prompt='Adopter ID', type=int, help='ID of the adopter')
def adopt_pet(pet_id, adopter_id):
    """Process a pet adoption"""
    session = Session()
    
    pet = session.query(Pet).filter_by(id=pet_id, is_adopted=False).first()
    adopter = session.query(Adopter).filter_by(id=adopter_id).first()
    
    if not pet:
        click.echo("Pet not found or already adopted!")
        return
    
    if not adopter:
        click.echo("Adopter not found!")
        return
    
    adoption = Adoption(pet_id=pet_id, adopter_id=adopter_id)
    pet.is_adopted = True
    
    session.add(adoption)
    session.commit()
    
    click.echo(f"{pet.name} has been adopted by {adopter.name}!")
    session.close()

@cli.command()
def list_adoptions():
    """List all completed adoptions"""
    session = Session()
    adoptions = session.query(Adoption).all()
    
    if not adoptions:
        click.echo("No adoptions recorded.")
        return
    
    adoptions_data = {
        adoption.id: {
            'pet_name': adoption.pet.name,
            'adopter_name': adoption.adopter.name,
            'date': adoption.adoption_date.strftime('%Y-%m-%d')
        } for adoption in adoptions
    }
    
    click.echo("\nCompleted Adoptions:")
    click.echo("-" * 50)
    for adoption_id, data in adoptions_data.items():
        click.echo(f"ID: {adoption_id} | {data['pet_name']} adopted by {data['adopter_name']} on {data['date']}")
    session.close()

if __name__ == '__main__':
    cli()