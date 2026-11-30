from flask import Flask
from db import db, User, Students, Businesses
from flask_login import LoginManager


def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///prafi.sqlite'
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login' #Wohin nicht eingeloggte User weitergeleitet werden
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    with app.app_context():
        db.create_all()

    # Blueprints importieren und registrieren
    #from routes.stellen import bp as stellen_bp
    from auth import bp as auth_bp
    app.register_blueprint(auth_bp)
    #app.register_blueprint(stellen_bp)

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
