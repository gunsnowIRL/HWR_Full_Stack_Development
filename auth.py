from flask import (Blueprint, render_template, redirect, url_for, flash, request)
from flask_login import login_user, logout_user, login_required, current_user
from db import db, User, Students, Businesses
from werkzeug.security import generate_password_hash

bp = Blueprint('auth', __name__)

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password =request.form.get('password', '').strip()
        role = request.form.get('option', '').strip()

        if role not in ['student', 'company']:
            flash('Ungültige Rolle ausgewählt', 'error')
            return render_template('register.html')

        if role == 'student' and not email.endswith('@stud.hwr-berlin.de'):
            flash('Studenten müssen eine gültige HWR-Studenten-E-Mail-Adresse verwenden.', 'error')
            return render_template('register.html')

        if User.query.filter_by(email=email).first(): 
        #erstes email ist Spalte in der db, zweite ist Variable mit Eingabe aus dem Formular; first--> erster Treffer als Objekt zurückgeben, wenn es existiert, sonst None
            flash('Diese E-Mail-Adresse ist bereits vergeben.', 'error')
            return render_template('register.html')

        if role == 'student' or role == 'company':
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

    return render_template('register.html')