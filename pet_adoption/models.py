from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime
import os

Base = declarative_base()

class Pet(Base):
    __tablename__ = 'pets'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    species = Column(String(30), nullable=False)
    breed = Column(String(50))
    age = Column(Integer)
    is_adopted = Column(Boolean, default=False)
    
    adoptions = relationship("Adoption", back_populates="pet")

class Adopter(Base):
    __tablename__ = 'adopters'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(20))
    
    adoptions = relationship("Adoption", back_populates="adopter")

class Adoption(Base):
    __tablename__ = 'adoptions'
    
    id = Column(Integer, primary_key=True)
    pet_id = Column(Integer, ForeignKey('pets.id'), nullable=False)
    adopter_id = Column(Integer, ForeignKey('adopters.id'), nullable=False)
    adoption_date = Column(DateTime, default=datetime.utcnow)
    
    pet = relationship("Pet", back_populates="adoptions")
    adopter = relationship("Adopter", back_populates="adoptions")

DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///pet_adoption.db')
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)