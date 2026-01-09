from sqlalchemy import create_engine, text
from src.core.config import settings

# Создайте движок SQLAlchemy
engine = create_engine(settings.database_url)

# Выполните запрос на удаление записи из alembic_version
with engine.connect() as connection:
    connection.execute(text("DELETE FROM alembic_version;"))
    connection.commit()

print("Таблица alembic_version очищена.")
