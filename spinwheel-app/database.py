from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import urllib.parse

# Encode the password safely (this handles @, #, $, !, etc.)
password = urllib.parse.quote_plus("Test@123")

# ✅ Correct MySQL connection URL
DATABASE_URL = f"mysql+pymysql://root:{password}@localhost/spinwheel_db"

# Create SQLAlchemy engine and session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Base class for models
Base = declarative_base()
