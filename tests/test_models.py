import unittest
import tempfile
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pet_adoption.models import Pet, Adopter, Adoption, Base

class TestModels(unittest.TestCase):
    
    def setUp(self):
        self.test_db = tempfile.NamedTemporaryFile(delete=False)
        self.test_db.close()
        self.engine = create_engine(f'sqlite:///{self.test_db.name}')
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def tearDown(self):
        self.session.close()
        os.unlink(self.test_db.name)
    
    def test_pet_creation(self):
        pet = Pet(name="Buddy", species="Dog", breed="Golden Retriever", age=3)
        self.assertEqual(pet.name, "Buddy")
        self.assertEqual(pet.species, "Dog")
        self.assertFalse(pet.is_adopted)
    
    def test_adopter_creation(self):
        adopter = Adopter(name="John Doe", email="john@example.com", phone="123-456-7890")
        self.assertEqual(adopter.name, "John Doe")
        self.assertEqual(adopter.email, "john@example.com")
    
    def test_adoption_process(self):
        pet = Pet(name="Max", species="Cat", breed="Persian", age=2)
        adopter = Adopter(name="Jane Smith", email="jane@example.com", phone="098-765-4321")
        
        self.session.add(pet)
        self.session.add(adopter)
        self.session.commit()
        
        adoption = Adoption(pet_id=pet.id, adopter_id=adopter.id)
        self.session.add(adoption)
        self.session.commit()
        
        self.assertEqual(adoption.pet_id, pet.id)
        self.assertEqual(adoption.adopter_id, adopter.id)

if __name__ == '__main__':
    unittest.main()