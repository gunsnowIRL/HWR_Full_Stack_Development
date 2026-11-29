from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
db = SQLAlchemy()


class StudyProgram(db.Model):
    __tablename__ = 'study_programs'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)

class User(UserMixin,db.Model):
    __tablename = 'users'

    id= db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash=db.Column(db.String(64))
    role=db.Column(db.String(20), nullable=False, default='student') #student, company (, admin?)

    def set_password(self,password):
        self.password_hash=generate_password_hash(password)

    def check_password(self,password):
        return check_password_hash(self.password_hash,password)

class Students(db.Model):
    __tablename__ = 'students'

    id= db.Column(db.Integer, primary_key=True)
    user_id=db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    study_program_id=db.Column(db.Integer, db.ForeignKey('study_programs.id'), nullable=False)
    username = db.Column(db.String(120), nullable=False, unique=True) #Fragwürdig: vllt unique=False, Namen kann es ja mehrmals geben
    phone_number=db.Column(db.Integer(20), nullable=True)
    semester=db.Column(db.Integer, nullable=True)
    #bio_text=db.Column(db.String(500), nullable=True) --> optional, vllt später hinzufügen
    #avatar_url=db.Column(db.String(500), nullable=True) --> optional, vllt später hinzufügen

class Business(db.Model):
    __tablename__ = 'business'

    id= db.Column(db.Integer, primary_key=True)
    user_id=db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    company_name=db.Column(db.String(120), nullable=False, unique=True)
    industry=db.Column(db.String(120), nullable=True)
    #company_description=db.Column(db.String(500), nullable=True) --> optional, vllt später hinzufügen
    #logo_url=db.Column(db.String(500), nullable=True) --> optional, vllt später hinzufügen
    #website_url=db.Column(db.String(500), nullable=True) --> lässt sich das iwie anders lösen?
    