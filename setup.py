#!/usr/bin/env python3
"""
Setup script for Pet Adoption Centre
"""
from pet_adoption.models import Base, engine

def setup_database():
    """Initialize the database"""
    print("Setting up database...")
    Base.metadata.create_all(engine)
    print("Database setup complete!")

if __name__ == "__main__":
    setup_database()