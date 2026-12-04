from flask import (Blueprint, render_template, redirect, url_for, flash, request)
from flask_login import login_user, logout_user, login_required, current_user
from db import db, User, Students, Businesses
from werkzeug.security import generate_password_hash, check_password_hash

from forms import LoginForm, RegistrationForm

bp = Blueprint('auth', __name__)

@bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        email = form.email.data.strip()
        password =form.password.data.strip()
        role = form.role.data

        new_user = User(
                    email=email, 
                    role=role,
                    password_hash = generate_password_hash(password)
                    )
        db.session.add(new_user)
        db.session.flush() #Objekt wird in db geschrieben & erhält sofort eine ID

        if role == 'student':
            username = request.form.get('username', '').strip()
            profile = Students(
                user_id = new_user.id,
            )
            db.session.add(profile)
            db.session.flush()

        elif role == 'company':
            company_name = request.form.get('company_name','').strip()
            profile = Businesses(
                user_id = new_user.id,
                company_name = company_name
            )
            db.session.add(profile)
            db.session.flush()

        db.session.commit() #Objekt wird in db geschrieben & erhält sofort eine ID
        flash('Registrierung erfolgreich!', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html', form=form)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('stellen.index'))  # Redirect to the index page if already logged in

    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.strip()
        password =form.password.data.strip()
        user = User.query.filter_by(email=email).first()
        if  user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Erfolgreich eingeloggt!', 'success')
            return redirect(url_for('stellen.index')) #soll eig zu stellen weitergeleitet werden, da aber stellen noch nicht gemerged, erstmal auf Startseite weiterleiten
    return render_template('login.html', form=form)