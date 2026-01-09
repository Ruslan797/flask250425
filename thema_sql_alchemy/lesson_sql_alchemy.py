from thema_sql_alchemy.social_blogs_models import User
from thema_sql_alchemy.schemas import UserCreateSchema


def create_user(session, raw_data):
    try:
        validated_data = UserCreateSchema.model_validate_json(raw_data)

        user = User()

    except...:
        ...
