from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    CORS(app)

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(BASE_DIR, "inventory.db")

    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        from app.models.product import Product
        from app.models.reservation import Reservation
        db.create_all()

    from app.routes.product_routes import product_bp
    app.register_blueprint(product_bp)

    @app.route("/")
    def home():
        return {"message": "Inventory System API Running",
		"version": "1.0"}

    return app