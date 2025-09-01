import unittest
import tempfile
import os
from click.testing import CliRunner
from pet_adoption.cli import cli

class TestCLI(unittest.TestCase):
    
    def setUp(self):
        self.runner = CliRunner()
        self.test_db = tempfile.NamedTemporaryFile(delete=False)
        self.test_db.close()
        os.environ['DATABASE_URL'] = f'sqlite:///{self.test_db.name}'
    
    def tearDown(self):
        if 'DATABASE_URL' in os.environ:
            del os.environ['DATABASE_URL']
        if os.path.exists(self.test_db.name):
            os.unlink(self.test_db.name)
    
    def test_add_pet_command(self):
        result = self.runner.invoke(cli, ['add-pet'], input='Buddy\nDog\nGolden Retriever\n3\n')
        self.assertEqual(result.exit_code, 0)
        self.assertIn('Added Buddy to the adoption centre!', result.output)
    
    def test_list_pets_empty(self):
        result = self.runner.invoke(cli, ['list-pets'])
        self.assertEqual(result.exit_code, 0)
    
    def test_add_adopter_command(self):
        with self.runner.isolated_filesystem():
            result = self.runner.invoke(cli, ['add-adopter'], input='John Doe\njohn@test.com\n123-456-7890\n')
            self.assertEqual(result.exit_code, 0)
            self.assertIn('Registered John Doe as an adopter!', result.output)

if __name__ == '__main__':
    unittest.main()