"""
Database utilities for Pet Adoption Centre
"""
from pet_adoption.models import Session, Pet, Adopter, Adoption

def get_session():
    """Get database session"""
    return Session()

def close_session(session):
    """Close database session"""
    session.close()

def get_available_pets():
    """Get all available pets"""
    session = get_session()
    pets = session.query(Pet).filter_by(is_adopted=False).all()
    close_session(session)
    return pets

def get_all_adopters():
    """Get all registered adopters"""
    session = get_session()
    adopters = session.query(Adopter).all()
    close_session(session)
    return adopters