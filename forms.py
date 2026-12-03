from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, EmailField, ValidationError
from wtforms.validators import DataRequired, Email, Length, EqualTo
from db import User

class RegistrationForm(FlaskForm):
    email = EmailField(
        'E-Mail-Adresse', 
        validators = [DataRequired(message="E-Mail-Adresse ist erforderlich"), 
                      Email(message="Ungültige E-Mail-Adresse")]
    )

    password = PasswordField(
        'Passwort', 
        validators = [DataRequired(message="Passwort ist erforderlich"), 
                      Length(min=8, max=20, message="Passwort muss mindestens 8 und maximal 20 Zeichen lang sein")]
    )

    role = SelectField(
        'Ich registriere mich als',
        choices=[('student', 'Student*in der HWR Berlin'), ('company', 'Unternehmen')],
        validators=[DataRequired(message="Bitte wählen Sie eine Rolle aus")]
    )

    username = StringField('Vor- und Nachname')
    company_name = StringField('Firmenname')
    submit_bttn = SubmitField('Registrieren')

    def validate_email(self, email):
        email=email.data.strip()
        if User.query.filter_by(email=email).first(): #erstes email ist Spalte in der db, zweite ist Variable mit Eingabe aus dem Formular; first--> erster Treffer als Objekt zurückgeben, wenn es existiert, sonst None
            raise ValidationError('Diese E-Mail-Adresse ist bereits vergeben.')

        if self.role.data == 'student' and not email.endswith('@stud.hwr-berlin.de'):
            raise ValidationError('Studenten müssen eine gültige HWR-Studenten-E-Mail-Adresse verwenden.')

class LoginForm(FlaskForm):
    email = EmailField(
        'E-Mail-Adresse', 
        validators = [DataRequired(message="E-Mail-Adresse ist erforderlich"), 
                      Email(message="Ungültige E-Mail-Adresse")]
    )

    password = PasswordField(
        'Passwort', 
        validators = [DataRequired(message="Passwort ist erforderlich")]
    )

    submit_bttn = SubmitField('Einloggen')