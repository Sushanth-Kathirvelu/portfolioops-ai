import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()

# Read database configuration from environment variables
database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME", "portfolioops"),
)

if not os.getenv("DB_PASSWORD"):
    raise RuntimeError("DB_PASSWORD is missing from the environment")

# Create the database engine
engine = create_engine(
    database_url,
    echo=False,
    pool_pre_ping=True
)

# Create a factory for database sessions
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Base class for future database models
class Base(DeclarativeBase):
    pass