from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///backend/database/sample.db"

engine = create_engine(DATABASE_URL, echo=True)