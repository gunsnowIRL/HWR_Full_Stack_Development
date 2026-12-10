from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
db = SQLAlchemy()


class StudyProgram(db.Model):
    __tablename__ = 'study_programs'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)

    
class User(UserMixin,db.Model):
    __tablename__ = 'users'

    id= db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash=db.Column(db.String(255), nullable=False)
    role=db.Column(db.String(20), nullable=False, default='student') #student, company 

    def set_password(self,password):
        self.password_hash=generate_password_hash(password)

    def check_password(self,password):
        return check_password_hash(self.password_hash,password)

      
class Students(db.Model):
    __tablename__ = 'student_profiles'

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    study_program_id=db.Column(db.Integer, db.ForeignKey('study_programs.id'), nullable=True)
    username = db.Column(db.String(120), nullable=False, unique=False) 
    phone_number=db.Column(db.String(20), nullable=True)
    semester=db.Column(db.Integer, nullable=True)
    linked_in_url=db.Column(db.String(500), nullable=True)
    bio_text=db.Column(db.String(500), nullable=True) 
    #avatar_url=db.Column(db.String(500), nullable=True) --> optional, vllt später hinzufügen

    
class Businesses(db.Model):
    __tablename__ = 'company_profiles'

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    company_name=db.Column(db.String(120), nullable=False, unique=True)
    industry=db.Column(db.String(120), nullable=True)
    #company_description=db.Column(db.String(500), nullable=True) --> optional, vllt später hinzufügen
    #logo_url=db.Column(db.String(500), nullable=True) --> optional, vllt später hinzufügen
    #website_url=db.Column(db.String(500), nullable=True) --> lässt sich das iwie anders lösen?
      
      
class Message(db.Model):
    __tablename__ = 'messages'

    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    status = db.Column(db.String, default='unread')
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    sender = db.relationship('User', foreign_keys=[sender_id], backref='sent_messages')
    receiver = db.relationship('User', foreign_keys=[receiver_id], backref='received_messages')
    

class JobPosts(db.Model):
    __tablename__ = 'job_posts'
    
    __table_args__ = (
        db.CheckConstraint(
            "status IN ('active', 'archived')",
            name='check_job_post_status'
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.Text, nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey('company_profiles.user_id'), nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    employment_type = db.Column(db.String, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    salary = db.Column(db.Float)
    website_link = db.Column(db.String)
    duration_months = db.Column(db.Integer)
    study_program_id = db.Column(db.Integer, db.ForeignKey('study_programs.id'), nullable=False)
    status = db.Column(db.String, nullable=False, default='active') 
    location = db.Column(db.String, nullable=False) 

    company = db.relationship('Businesses', backref='job_posts')
    study_program = db.relationship('StudyProgram', backref='job_posts')
    
    
class LikedJobPosts(db.Model):
    __tablename__ = 'liked_job_posts'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student_profiles.user_id'), nullable=False)
    job_post_id = db.Column(db.Integer, db.ForeignKey('job_posts.id'), nullable=False)

    student = db.relationship('Students', backref='liked_job_posts')
    job_post = db.relationship('JobPosts', backref='liked_by_students')
    
    
class Applicants(db.Model):
    __tablename__ = 'applicants'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student_profiles.user_id'), nullable=False)
    job_post_id = db.Column(db.Integer, db.ForeignKey('job_posts.id'), nullable=False)
    application_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    status = db.Column(db.String, default='pending')
    cv_url = db.Column(db.String, nullable=False)

    student = db.relationship('Students', backref='applications')
    job_post = db.relationship('JobPosts', backref='applicants')
