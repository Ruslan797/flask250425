from sqlalchemy import create_engine, select, and_
from sqlalchemy.orm import sessionmaker
from pathlib import Path
from dotenv import load_dotenv
from social_blogs_models import User
import os

BASE_DIR = Path(__file__).parent.parent

load_dotenv(BASE_DIR / '.env')

DB_URL = os.getenv("DB_URL")

engine = create_engine(DB_URL)
session = sessionmaker(bind=engine)()

stmt = select(User.id, User.first_name, User.rating).where(and_(User.rating > 5, User.role_id == 3))
data = session.execute(stmt).scalars().all()

print(data)