from decouple import config
from sqlalchemy import create_engine, MetaData
import databases

# Leer las variables de entorno desde el archivo .env
DATABASE_HOST = config('DATABASE_HOST', default='localhost')
DATABASE_PORT = config('DATABASE_PORT', default='5432', cast=int)
DATABASE_NAME = config('DATABASE_NAME', default='tourconnect_db')
DATABASE_USER = config('DATABASE_USER', default='postgres')
DATABASE_PASSWORD = config('DATABASE_PASSWORD', default='')

# URL para operaciones asíncronas (app principal)
DATABASE_URL = f'postgresql+asyncpg://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}'

# URL para operaciones síncronas (migraciones, scripts)
SYNC_DATABASE_URL = f'postgresql://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}'

# Conexión a la base de datos (asíncrona)
database = databases.Database(DATABASE_URL)
metadata = MetaData()

# Motor SQLAlchemy para operaciones síncronas (ej. migraciones)
engine = create_engine(SYNC_DATABASE_URL)