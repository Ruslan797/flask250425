from datetime import datetime

from pydantic import BaseModel, Field, EmailStr, model_validator
from sqlalchemy.orm import sessionmaker

from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError, DataError
from sqlalchemy.sql.functions import func

from thema_sql_alchemy.db import DBConnector
from thema_sql_alchemy.social_blogs_models import User, News
from thema_sql_alchemy.schemas import UserCreateSchema, UserResponseSchema

#
# def create_user(session, raw_data):
#     try:
#         validated_data = UserCreateSchema.model_validate_json(raw_data)
#
#         user = User(**validated_data.model_dump())
#
#         session.add(user)
#         session.commit()
#
#         return UserResponseSchema.model_validate(user)
#
#     except ValidationError as exc:
#         raise ValueError(f"Error: {exc}")
#
#     except (IntegrityError, DataError) as exc:
#         session.rollback()
#
#         raise exc
#


from datetime import datetime
from pydantic import BaseModel, Field, EmailStr, model_validator
from sqlalchemy.orm import sessionmaker
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError, DataError
from sqlalchemy import create_engine, select


from thema_sql_alchemy import social_blogs_models
from thema_sql_alchemy.db import DBConnector

engine = create_engine(
        'mysql+pymysql://ich1:ich1_password_ilovedbs@ich-edit.edu.itcareerhub.de:3306/social_blogs'
)



def create_user(session, raw_data):
    try:
        validated_data = UserCreateSchema.model_validate_json(raw_data)
        user = User(**validated_data.model_dump(exclude={'repeat_password'}))
        session.add(user)
        session.commit()
        return UserResponseSchema.model_validate(user)
    except ValidationError as exc:
        raise ValueError(f"Validation Error: {exc}")
    except (IntegrityError, DataError) as exc:
        session.rollback()
        raise ValueError(f"Database Error: {exc}")


def get_user_by_id(session, user_id):
    user = session.get(User, user_id)

    if not user:
        raise ValueError(
            f"User with ID {user_id} not found"
        )

    return UserResponseSchema.model_validate(user)


with DBConnector(engine) as session:
    json_data = """{
        "first_name": "John",
        "last_name": "Doe",
        "email": "john.green@gmail.com",
        "password": "MySecurePassword",
        "repeat_password": "MySecurePassword",
        "phone": "+1 234 567 8901",
        "role": 3
    }"""

    try:
        created_user = create_user(session=session, raw_data=json_data)
        print("OUR USER WAS CREATED")
        print(creat_user)
    except Exception as err:
        print(f"ERROR: {err}")


    try:
        user = get_user_by_id(session=session, user_id=5)

        print("USER WAS FOUND")
        print(user.model_dump_json(indent=4))
    except ValueError as exc:
        print(exc)
        

# stmt = select(User).where(User.rating > 5)
#
# data = session.execute(stmt).scalars().all()
#
# print(data)
#
# resp = [
#     UserResponseSchema.model_validate(u)
#     for u in data
# ]
#
# print(resp)

# stmt = select(User).where(User.last_name.like("B%"))
#
# print(stmt)
#
# data = session.execute(stmt).scalars().all()
#
# print(data)
#
# resp = [
#     UserResponseSchema.model_validate(u)
#     for u in data
# ]
#
# print(resp)

# stmt = select(User).where(User.rating.between(5, 7))
#
# print(stmt)
#
# data = session.execute(stmt).scalars().all()
#
# print(data)
#
# resp = [
#     UserResponseSchema.model_validate(u)
#     for u in data
# ]
#
# print(resp)

# stmt = select(User)  # SELECT * FROM 'users'
# stmt = select(User).where(User.role_id == 3)
# stmt = select(
#     User.email,
#     User.role_id
# ).where(User.role_id == 3)
#
# print("RAW QUERY")
# print(stmt)
# print("RAW QUERY")
# users = session.execute(stmt).scalars().all()
#
# print(users)
from sqlalchemy import select, and_, or_, not_, desc

stmt = (
    select(User.email, User.role_id, User.rating)
    .where(
        and_(
            User.role_id == 3,
            User.rating < 6
        )
    ).order_by(User.rating)
)

print(stmt)

data = session.execute(stmt).scalars().all()

print(data)

for u in data:  # type: User
    # print(u.email, u.rating, u.role_id)
    print(u)

stmt = (
    select(
        User.role_id,
        func.avg(User.rating)
    ).group_by(User.role_id)
)

print(stmt)

data = session.execute(stmt).all()

print(data)

stmt = (
    select(
        func.count(News.id)
    ).where(
        News.moderated == 1
    )
)

print(stmt)

data = session.execute(stmt).scalar()
