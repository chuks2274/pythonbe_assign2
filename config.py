import os # Import OS module for environment variable access
from dotenv import load_dotenv # Import load_dotenv to load .env file variables

# Load environment variables from a .env file if present
load_dotenv()

class Config:
    # Base configuration shared across environments
    SECRET_KEY = os.getenv('SECRET_KEY', 'supersecret')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CACHE_TYPE = "SimpleCache"
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')  

# Development config with debug mode enabled
class DevelopmentConfig(Config):
    DEBUG = True
    # Use DATABASE_URL if provided, else fallback to SQLite dev.db
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///dev.db')

# Enable testing mode for the application
class TestingConfig(Config):
    TESTING = True
    # Use SQLite database dedicated for testing purposes
    SQLALCHEMY_DATABASE_URI = 'sqlite:///test.db'