from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class StudyProgram(db.Model):
    __tablename__ = 'study_programs'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)