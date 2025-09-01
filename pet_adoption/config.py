"""
Configuration settings for Pet Adoption Centre
"""
import os


DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///pet_adoption.db')


APP_NAME = "Pet Adoption Centre"
VERSION = "1.0.0"


DEFAULT_PAGE_SIZE = 10