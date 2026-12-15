import os

from flask import Blueprint, current_app, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from db import db, User, Students, Businesses, StudyProgram
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

from forms import LoginForm, StudentRegistrationForm, CompanyRegistrationForm, EditStudentProfile, EditCompanyProfile

#Informiert u.a hier: https://flask.palletsprojects.com/en/stable/blueprints/
bp = Blueprint('auth', __name__)

@bp.route('/register')
def register():
    return render_template('register.html')

@bp.route('/register/company', methods=['GET','POST'])
def register_company():
    form=CompanyRegistrationForm()
    if form.validate_on_submit():
        email = form.email.data.strip()
        password =form.password.data
        new_user = User(
                    email=email,
                    role='company',
                    password_hash = generate_password_hash(password)
                    )

        db.session.add(new_user)
        db.session.flush()
        
        profile = Businesses(
            user_id = new_user.id,
            company_name = form.company_name.data.strip()
            )
        db.session.add(profile)
        db.session.flush()

        db.session.commit() #Objekt wird in db geschrieben & erhält sofort eine ID
        flash('Registrierung erfolgreich!', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register_company.html', form=form) 

@bp.route('/register/students', methods=['GET','POST'])
def register_students():
    form = StudentRegistrationForm()
    if form.validate_on_submit():
        email = form.email.data.strip()
        password =form.password.data

        new_user = User(
                    email=email, 
                    role = 'student',
                    password_hash = generate_password_hash(password)
                    )
        db.session.add(new_user)
        db.session.flush() #Objekt wird in db geschrieben & erhält sofort eine ID

        profile = Students(
                user_id = new_user.id,
                username = form.username.data.strip(),
            )
        db.session.add(profile)
        db.session.flush()

        db.session.commit() #Objekt wird in db geschrieben & erhält sofort eine ID
        flash('Registrierung erfolgreich!', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register_student.html', form=form)

#Informiert u.a hier: https://flask-login.readthedocs.io/en/latest/#flask-login ;
#https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-v-user-logins
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('stellen.index'))  # Redirect to the index page if already logged in

    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.strip()
        password =form.password.data
        user = User.query.filter_by(email=email).first()
        if  user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Erfolgreich eingeloggt!', 'success')
            return redirect(url_for('stellen.index')) #soll eig zu stellen weitergeleitet werden, da aber stellen noch nicht gemerged, erstmal auf Startseite weiterleiten
        else:
            flash('Email-Adresse oder Passwort ist ungültig!', 'danger')
    return render_template('login.html', form=form)
#Informiert u.a hier: https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-v-user-logins
@bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login')) 

@bp.route('/student_profile')
@login_required
def student_profile():
    student_profile = Students.query.filter_by(user_id=current_user.id).first()
    if not student_profile:
        flash('Studentenprofil nicht gefunden.', 'danger')
        return redirect(url_for('stellen.index'))  # Redirect to the index page or any other appropriate page

    return render_template('profile_student.html', student=student_profile)

@bp.route('/company_profile')
@login_required
def company_profile():
    company_profile = Businesses.query.filter_by(user_id=current_user.id).first()
    if not company_profile:
        flash('Unternehmensprofil nicht gefunden','danger')
        return redirect(url_for('stellen.index'))
    return render_template('profile_company.html', company=company_profile)

@bp.route('/edit_student_profile', methods=['GET', 'POST'])
@login_required
def edit_student_profile():
    student_profile= Students.query.filter_by(user_id=current_user.id).first()
    if not student_profile:
        flash('Studentenprofil nicht gefunden.', 'danger')
        return redirect(url_for('stellen.index'))  # Redirect to the index page or any other appropriate page

    form = EditStudentProfile(obj=student_profile)
    #Informiert u.a hier (bezüglich choices):https://wtforms.readthedocs.io/en/2.3.x/fields/#wtforms.fields.SelectField
    form.study_program_id.choices = [(sp.id, sp.name) for sp in StudyProgram.query.all()]
    
    if form.validate_on_submit():
        student_profile.username = form.username.data.strip()
        student_profile.phone_number = form.phone_number.data.strip()
        student_profile.study_program_id = form.study_program_id.data if form.study_program_id.data != 0 else None
        student_profile.semester = form.semester.data
        student_profile.linked_in_url = form.linked_in_url.data
        student_profile.bio_text = form.bio_text.data.strip()
        
        avatar_file = form.avatar.data 
        if avatar_file and hasattr(avatar_file, 'filename') and avatar_file.filename:
            #Informiert u.a hier (auch bezüglich secure_filename() und save()):https://flask-wtf.readthedocs.io/en/1.2.x/form/ ; https://blog.miguelgrinberg.com/post/handling-file-uploads-with-flask
            avatar_name = secure_filename(avatar_file.filename)  # Sicherstellen, dass der Dateiname sicher ist
            #Informiert u.a hier: https://www.geeksforgeeks.org/python/how-to-create-directory-if-it-does-not-exist-using-python/ ; https://www.w3schools.com/python/ref_os_makedirs.asp
            images_folder = os.path.join(current_app.root_path, 'static', 'images')
            os.makedirs(images_folder, exist_ok=True)
            avatar_file.save(os.path.join(images_folder, avatar_name))  
            student_profile.avatar = avatar_name  # Speichern des Avatar-Dateinamens in der Datenbank
        documents_file = form.documents.data 
        #Informiert u.a hier (bezüglich hasattr()):https://stackabuse.com/bytes/check-if-an-object-has-an-attribute-in-python/ 
        if documents_file and hasattr(documents_file, 'filename') and documents_file.filename : 
            documents_name = secure_filename(documents_file.filename)
            docs_folder =os.path.join(current_app.root_path, 'static', 'documents_upload' )
            os.makedirs(docs_folder, exist_ok=True) 
            documents_file.save(os.path.join(docs_folder, documents_name))
            student_profile.documents = documents_name 

        db.session.commit()
        flash('Profil erfolgreich aktualisiert!', 'success')
        job_post_id = request.args.get('job_post_id', type=int)
        if job_post_id:
            return redirect(url_for('applications.apply', job_post_id=job_post_id))
        return redirect(url_for('auth.student_profile'))
    return render_template('edit_student_profile.html', form=form, student=student_profile)

@bp.route('/edit_company_profile', methods=['GET', 'POST'])
@login_required
def edit_company_profile():
    company_profile = Businesses.query.filter_by(user_id=current_user.id).first()
    if not company_profile:
        flash('Unternehmensprofil nicht gefunden','danger')
        return redirect(url_for('stellen.index'))

    form = EditCompanyProfile(obj=company_profile)

    if form.validate_on_submit():
        company_profile.company_name = form.company_name.data.strip()
        company_profile.industry = form.industry.data.strip()
        company_profile.website_url = form.website_url.data
        company_profile.company_description = form.company_description.data.strip()

        avatar_file = form.avatar.data 
        if avatar_file and hasattr(avatar_file, 'filename') and avatar_file.filename:
            avatar_name = secure_filename(avatar_file.filename)  # Sicherstellen, dass der Dateiname sicher ist
            images_folder= os.path.join(current_app.root_path, 'static', 'images' )
            os.makedirs(images_folder, exist_ok=True)
            avatar_file.save(os.path.join(images_folder, avatar_name))
            company_profile.avatar = avatar_name

        db.session.commit()
        flash('Profil erfolgreich aktualisiert!', 'success')
        return redirect(url_for('auth.company_profile'))
    return render_template('edit_company_profile.html', form=form, company=company_profile)