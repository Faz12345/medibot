import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('PJcspZp35lKDvqbkW8pSR3Ohnh9eEBHAC5PDgTrabUNfdG0zFvSFs6fcUOBGt6XjoBBt7bjsA2fsI9JXoY23Cw') or 'your-super-secret-key-change-in-production'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('c128254eedf8e208a247a3ee469df05c4a9660c7f7f3c27fc033f9fe170083b5') or 'jwt-secret-change-in-production'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)
    
class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or 'sqlite:///dev.db'

class ProductionConfig(Config):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
