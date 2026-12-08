from flask import (Blueprint, render_template, redirect, url_for, flash, request)
from flask_login import login_user, logout_user, login_required, current_user
from db import db, User, Students, Businesses
from werkzeug.security import generate_password_hash, check_password_hash

from forms import LoginForm, StudentRegistrationForm, CompanyRegistrationForm, EditStudentProfile, StudentProfile

bp = Blueprint('auth', __name__)

@bp.route('/register', methods=['POST'])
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
    return render_template('login.html', form=form)

@bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))  # Redirect to the login page after logout

@bp.route('/student_profile')
@login_required
def student_profile():
    student_profile = Students.query.filter_by(user_id=current_user.id).first()
    if not student_profile:
        flash('Studentenprofil nicht gefunden.', 'danger')
        return redirect(url_for('stellen.index'))  # Redirect to the index page or any other appropriate page

    return render_template('profile_student.html', student=student_profile)

@bp.route('/edit_student_profile', methods=['GET', 'POST'])
@login_required
def edit_student_profile():
    student_profile= Students.query.filter_by(user_id=current_user.id).first()
    if not student_profile:
        flash('Studentenprofil nicht gefunden.', 'danger')
        return redirect(url_for('stellen.index'))  # Redirect to the index page or any other appropriate page

    form = EditStudentProfile(obj=student_profile)

    if form.validate_on_submit():
        student_profile.username = form.username.data.strip()
        student_profile.phone_number = form.phone_number.data.strip()
        student_profile.semester = form.semester.data
        student_profile.linked_in_url = form.linked_in_url.data
        student_profile.bio_text = form.bio_text.data.strip()

        db.session.commit()
        flash('Profil erfolgreich aktualisiert!', 'success')
        return redirect(url_for('auth.student_profile'))
    return render_template('edit_student_profile.html', form=form, student=student_profile)