from flask import Flask, render_template
from db import db, User, Students, Businesses, init_db
from flask_login import LoginManager


def create_app():
    app = Flask(__name__)

    #Informiert u.a hier:https://flask.palletsprojects.com/en/stable/config/#SECRET_KEY
    app.config['SECRET_KEY']= '8c7ab3e6f14cb59ee85158494d149595ca94d1ff7621c7f6f771ae24f58bb8f7'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///prafi.sqlite'
    db.init_app(app)

    #Informiert u.a hier: https://flask-login.readthedocs.io/en/latest/#flask-login ; https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-v-user-logins
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login' #Wohin nicht eingeloggte User weitergeleitet werden
    login_manager.login_message = 'Bitte melden Sie sich an, um diese Seite aufzurufen.'
    login_manager.login_message_category = 'warning'
    login_manager.init_app(app)
    app.cli.add_command(init_db)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    with app.app_context():
        db.create_all()

    # Blueprints importieren und registrieren
    from applications import bp as applications_bp
    from stellen import bp as stellen_bp
    from auth import bp as auth_bp
    from stellen_verwalten import bp as stellen_verwalten_bp
    from favorites import bp as favorites_bp
    app.register_blueprint(applications_bp)
    app.register_blueprint(stellen_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(stellen_verwalten_bp)
    app.register_blueprint(favorites_bp)
    
    return app


if __name__ == "__main__":
    create_app().run(debug=True)
