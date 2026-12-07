from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class StudyProgram(db.Model):
    __tablename__ = 'study_programs'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)
    
    
class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String, nullable=False, unique=True)
    password_hash = db.Column(db.String, nullable=False)
    role = db.Column(db.String, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())

    student_profile = db.relationship('StudentProfile', uselist=False) #1:1 Beziehung zwischen User und StudentProfile durch uselist=False
    company_profile = db.relationship('CompanyProfile', uselist=False) #1:1 Beziehung zwischen User und CompanyProfile

class StudentProfile(db.Model):
    __tablename__ = 'student_profiles'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    first_name = db.Column(db.String, nullable=False)
    last_name = db.Column(db.String, nullable=False)
    phone_number = db.Column(db.String, nullable=False)
    study_program_id = db.Column(db.Integer, db.ForeignKey('study_programs.id'), nullable=False)
    semester = db.Column(db.Integer)
    bio = db.Column(db.Text)
    avatar_url = db.Column(db.String)
    cv_url = db.Column(db.String)

    study_program = db.relationship('StudyProgram', backref='student_profiles')

class CompanyProfile(db.Model):
    __tablename__ = 'company_profiles'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    company_name = db.Column(db.String, nullable=False)
    contact_person = db.Column(db.String, nullable=False)
    phone_number = db.Column(db.String, nullable=False)
    company_description = db.Column(db.Text)
    industry = db.Column(db.String)
    logo_url = db.Column(db.String)
    website_link = db.Column(db.String)
    certified = db.Column(db.Boolean, default=False)
    
    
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

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.Text, nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey('company_profiles.id'), nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    employment_type = db.Column(db.String, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    salary = db.Column(db.Float)
    website_link = db.Column(db.String)
    duration_months = db.Column(db.Integer)
    study_program_id = db.Column(db.Integer, db.ForeignKey('study_programs.id'), nullable=False)

    company = db.relationship('CompanyProfile', backref='job_posts')
    study_program = db.relationship('StudyProgram', backref='job_posts')
    
    
class LikedJobPosts(db.Model):
    __tablename__ = 'liked_job_posts'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student_profiles.id'), nullable=False)
    job_post_id = db.Column(db.Integer, db.ForeignKey('job_posts.id'), nullable=False)

    student = db.relationship('StudentProfile', backref='liked_job_posts')
    job_post = db.relationship('JobPosts', backref='liked_by_students')
    
    
class Applicants(db.Model):
    __tablename__ = 'applicants'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student_profiles.id'), nullable=False)
    job_post_id = db.Column(db.Integer, db.ForeignKey('job_posts.id'), nullable=False)
    application_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    status = db.Column(db.String, default='pending')
    cv_url = db.Column(db.String, nullable=False)

    student = db.relationship('StudentProfile', backref='applications')
    job_post = db.relationship('JobPosts', backref='applicants')
    
    
