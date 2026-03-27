import os
from app.utils.resource_path import get_data_path

class Config:
    SECRET_KEY = os.urandom(32)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB upload limit

class DevelopmentConfig(Config):
    DEBUG = True
    # use absolute path to prevent 'unable to open database file'
    db_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'storage', 'database'))
    if not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)
    db_path = os.path.join(db_dir, 'sms_dev.db')
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{db_path}'
    SQLALCHEMY_ENGINE_OPTIONS = {'connect_args': {'check_same_thread': False}}

class ProductionConfig(Config):
    DEBUG = False
    db_path = get_data_path('database/sms.db')
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{db_path}'
    SQLALCHEMY_ENGINE_OPTIONS = {'connect_args': {'check_same_thread': False}}

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
}
