from flask import Flask
from flask_migrate import Migrate

from src.core.db import db
from src.core.config import settings

from src.routers.main import main_bp
from src.routers.questions import questions_bp
from src.routers.categories import categories_bp


def create_app() -> Flask:
    app = Flask(__name__)

    # Загружаем конфиг из твоего Pydantic Settings
    app.config.update(settings.get_flask_config())

    # Подключаем SQLAlchemy к Flask-приложению
    db.init_app(app)

    # Включаем Flask-Migrate (после этого появятся команды: flask db ...)
    Migrate(app, db)

    # импортируем модели, чтобы Alembic/Flask-Migrate "увидели" таблицы
    # (иначе migrate может создать пустую миграцию)
    import src.models  # noqa: F401

    # Регистрируем blueprints
    app.register_blueprint(main_bp)          # /
    app.register_blueprint(questions_bp)     # /questions
    app.register_blueprint(categories_bp)    # /categories

    return app


# Flask CLI ищет переменную app по умолчанию
app = create_app()
