import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base


# --------------------------------------------------
# LOAD .ENV FROM PROJECT ROOT
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# --------------------------------------------------
# READ MYSQL CONFIGURATION
# --------------------------------------------------

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_PORT = os.getenv("MYSQL_PORT")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")


# --------------------------------------------------
# DEBUG INFORMATION
# --------------------------------------------------

print("===================================")
print("MySQL Configuration")
print("===================================")
print("ENV file:", ENV_FILE)
print("ENV exists:", ENV_FILE.exists())
print("MySQL Host:", MYSQL_HOST)
print("MySQL Port:", MYSQL_PORT)
print("MySQL User:", MYSQL_USER)
print("MySQL Database:", MYSQL_DATABASE)
print("===================================")


# --------------------------------------------------
# VALIDATE ENVIRONMENT VARIABLES
# --------------------------------------------------

if not MYSQL_USER:
    raise ValueError("MYSQL_USER is missing from .env")

if not MYSQL_PASSWORD:
    raise ValueError("MYSQL_PASSWORD is missing from .env")

if not MYSQL_DATABASE:
    raise ValueError("MYSQL_DATABASE is missing from .env")


# --------------------------------------------------
# CREATE DATABASE URL
# --------------------------------------------------

database_url = URL.create(
    drivername="mysql+pymysql",
    username=MYSQL_USER,
    password=MYSQL_PASSWORD,
    host=MYSQL_HOST,
    port=int(MYSQL_PORT),
    database=MYSQL_DATABASE,
)


# --------------------------------------------------
# CREATE SQLALCHEMY ENGINE
# --------------------------------------------------

engine = create_engine(
    database_url,
    echo=False,
    pool_pre_ping=True
)


# --------------------------------------------------
# SESSION
# --------------------------------------------------

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# --------------------------------------------------
# BASE MODEL
# --------------------------------------------------

Base = declarative_base()


# --------------------------------------------------
# DATABASE DEPENDENCY
# --------------------------------------------------

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()