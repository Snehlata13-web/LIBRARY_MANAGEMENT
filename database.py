from sqlalchemy import create_engine #to store data in database
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "postgresql://postgres:1234@localhost:5432/LIBRARY_MANAGEMENT"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)


