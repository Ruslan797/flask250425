# ORM --> Object Relation Mapping

"postgresql+psycopg2://my_user:strong_PASSWORD@localhost:5432/my_database"
"mysql+pymysql://my_user:strong_PASSWORD@localhost:3306/my_database"

"sqlite:///path/to/our/db/file.db"
"sqlite:///:memory:"

"postgresql+psycopg2://my_user:strong_PASSWORD@localhost:5432/my_database"
"mysql+pymysql://my_user:strong_PASSWORD@localhost:3306/my_database"

"sqlite:///path/to/our/db/file.db"
"sqlite:///:memory:"

#
from typing import Optional, List
from sqlalchemy import String, Integer, create_engine, ForeignKey, Text, Table, Column, Float
from sqlalchemy.orm import (
    sessionmaker,
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship
)
from pathlib import Path

BASE_DIR: Path = Path(__file__).parent.parent
DB_PATH: Path = BASE_DIR / 'test_database.db'

engine = create_engine(
    url=f"sqlite:///{DB_PATH}",
    echo=True  # Only in debug mode!
)

Session = sessionmaker(bind=engine)
session = Session()

class Base(DeclarativeBase):
    __abstract__ = True
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

users_projects = Table(
    'users_projects',
    Base.metadata,
    Column('user_id', ForeignKey('users.id'), primary_key=True),
    Column('project_id', ForeignKey('projects.id'), primary_key=True),
)

class User(Base):
    __tablename__ = 'users'
    name: Mapped[str] = mapped_column(String(30))
    surname: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    email: Mapped[str] = mapped_column(String(100), index=True, unique=True)
    rating: Mapped[float] = mapped_column(Float, default=1.0)
    age: Mapped[int] = mapped_column(Integer)

    addresses: Mapped[List["Address"]] = relationship(
        'Address',
        back_populates='user'
    )
    projects: Mapped[List["Project"]] = relationship(
        secondary=users_projects,
        back_populates='users'
    )

class Project(Base):
    __tablename__ = 'projects'
    name: Mapped[str] = mapped_column(String(50))
    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True
    )
    users: Mapped[List["User"]] = relationship(
        secondary=users_projects,
        back_populates='projects'
    )

class Address(Base):
    __tablename__ = 'addresses'
    country: Mapped[str] = mapped_column(String(20))
    city: Mapped[str] = mapped_column(String(60))
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('users.id')
    )
    user: Mapped["User"] = relationship(
        'User',
        back_populates='addresses'
    )

Base.metadata.create_all(bind=engine)

# Создание пользователей
user1 = User(name="John", surname="Doe", email="john.doe@example.com", age=30)
user2 = User(name="Jane", surname="Smith", email="jane.smith@example.com", age=25)

# Создание проектов
project1 = Project(name="Project Alpha", description="Description for Project Alpha")
project2 = Project(name="Project Beta", description="Description for Project Beta")

# Создание адресов
address1 = Address(country="USA", city="New York", user=user1)
address2 = Address(country="UK", city="London", user=user2)

# Добавление проектов пользователям
user1.projects.append(project1)
user2.projects.append(project2)
user1.projects.append(project2)

# Добавление данных в сессию
session.add_all([user1, user2, project1, project2, address1, address2])

# Сохранение изменений в базе данных
session.commit()
