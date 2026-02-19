from flask import Flask
from flask_cors import CORS

from .config import Config, ensure_directories
from .extensions import db
from .routes.health import health_bp
from .routes.detect import detect_bp
from .routes.sessions import sessions_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    ensure_directories(app.config)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    db.init_app(app)

    with app.app_context():
        from . import models
        db.create_all()

    app.register_blueprint(health_bp, url_prefix="/api")
    app.register_blueprint(detect_bp, url_prefix="/api")
    app.register_blueprint(sessions_bp, url_prefix="/api")

    return app
