from flask import Flask
from db import db


def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///prafi.sqlite'
    db.init_app(app)

    with app.app_context():
        db.create_all()

    # Blueprints importieren und registrieren
    from routes.stellen import bp as stellen_bp
    app.register_blueprint(stellen_bp)

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
