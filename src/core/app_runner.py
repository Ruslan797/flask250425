# from flask import Flask
# from flask_migrate import Migrate
#
# from src.core.config import settings
# from src.core.db import db
#
# def init_database(app: Flask) -> None:
#     db.init_app(app)
#     migrate = Migrate()
#     migrate.init_app(app, db)
#
# def register_routers(app: Flask) -> None:
#     from src.routers.questions import questions_bp
#     from src.routers.categories import categories_bp
#
#     app.register_blueprint(questions_bp)
#     app.register_blueprint(categories_bp)
#
# def create_app() -> Flask:
#     app = Flask(__name__)
#     app.config.update(settings.get_flask_config())
#
#     init_database(app)
#     register_routers(app)
#
#     return app

# from flask import Flask
# from flask_migrate import Migrate
# from src.core.config import settings
# from src.core.db import db
#
# def init_database(app: Flask) -> None:
#     db.init_app(app)
#     migrate = Migrate()
#     migrate.init_app(app, db)
#
# def register_routers(app: Flask) -> None:
#     from src.routers.questions import questions_bp
#     from src.routers.categories import categories_bp
#
#     app.register_blueprint(questions_bp)
#     app.register_blueprint(categories_bp)
#
# def create_app() -> Flask:  # Уберите аргумент app
#     app = Flask(__name__)
#     app.config.update(settings.get_flask_config())
#
#     init_database(app)
#     register_routers(app)
#
#     return app
#
from flask import Flask
from flask_migrate import Migrate
from src.core.config import settings
from src.core.db import db

def create_app() -> Flask:
    app = Flask(__name__)
    app.config.update(settings.get_flask_config())

    db.init_app(app)
    migrate = Migrate(app, db)

    from src.routers.main import main_bp
    from src.routers.questions import questions_bp
    from src.routers.categories import categories_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(questions_bp)
    app.register_blueprint(categories_bp)

    return app
