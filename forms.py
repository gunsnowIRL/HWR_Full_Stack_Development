from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, SubmitField, SelectField, EmailField, ValidationError
from wtforms.validators import DataRequired, Email, Length, Optional
from db import User

class StudentRegistrationForm(FlaskForm):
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

    username = StringField(
        'Vor- und Nachname',
        validators=[DataRequired(message="Vor- und Nachname ist erforderlich")]
    )
    
    #study_program_id = SelectField(
    #   'Studiengang',
    #    coerce=int, 
    #    validators=[DataRequired(message="Bitte wählen Sie einen Studiengang aus")]
    #)
    #submit_bttn = SubmitField('Registrieren')

    def validate_email(self, email):
        email=email.data.strip()
        if User.query.filter_by(email=email).first(): #erstes email ist Spalte in der db, zweite ist Variable mit Eingabe aus dem Formular; first--> erster Treffer als Objekt zurückgeben, wenn es existiert, sonst None
            raise ValidationError('Diese E-Mail-Adresse ist bereits vergeben.')

        if not email.endswith('@stud.hwr-berlin.de'):
            raise ValidationError('Studenten müssen eine gültige HWR-Studenten-E-Mail-Adresse verwenden.')

class CompanyRegistrationForm(FlaskForm):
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

    company_name = StringField(
        'Firmenname',
        validators=[DataRequired(message="Firmenname ist erforderlich")]
    )

    submit_bttn = SubmitField('Registrieren')

    def validate_email(self, email):
        email=email.data.strip()
        if User.query.filter_by(email=email).first(): #erstes email ist Spalte in der db, zweite ist Variable mit Eingabe aus dem Formular; first--> erster Treffer als Objekt zurückgeben, wenn es existiert, sonst None
            raise ValidationError('Diese E-Mail-Adresse ist bereits vergeben.')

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

class StudentProfile(FlaskForm):
    username = StringField(
        'Vor- und Nachname',
        validators=[DataRequired(message="Vor- und Nachname ist erforderlich")]
    )
        
    study_program_id = SelectField(
        'Studiengang',
        coerce=int, 
        validators=[DataRequired(message="Bitte wählen Sie einen Studiengang aus")]
    )

    phone_number = StringField(
        'Telefonnummer',
        validators=[Length(max=20, message="Telefonnummer darf maximal 20 Zeichen lang sein")]
    )

    email = EmailField(
        'E-Mail-Adresse', 
        validators = [DataRequired(message="E-Mail-Adresse ist erforderlich"), 
                      Email(message="Ungültige E-Mail-Adresse")]
    )


    semester = StringField(
        'Semester',
        validators=[Length(max=10, message="Semester darf maximal 10 Zeichen lang sein")]
    )

    avatar = FileField(
        'Profilbild',
        validators=[FileAllowed(['jpg', 'png'], message="Nur JPG- und PNG-Dateien sind erlaubt")]
    )

    linked_in_url = StringField(
        'LinkedIn-Profil',
        validators=[Length(max=500, message="LinkedIn-Profil darf maximal 500 Zeichen lang sein")]
    )

    bio_text = StringField(
        'Biografie',
        validators=[Length(max=500, message="Biografie darf maximal 500 Zeichen lang sein")]
    )

class EditStudentProfile(FlaskForm):
    username = StringField(
        'Vor- und Nachname',
        validators=[DataRequired(message="Vor- und Nachname ist erforderlich")]
    )
    
    phone_number = StringField(
        'Telefonnummer',
        validators=[Length(max=20, message="Telefonnummer darf maximal 20 Zeichen lang sein")]
    )
    
    avatar = FileField(
        'Profilbild',
        validators=[FileAllowed(['jpg', 'png'], message="Nur JPG- und PNG-Dateien sind erlaubt")]
    )

    documents = FileField(
        'Lebenslauf',
        validators=[FileAllowed(['pdf', 'doc'], message="Nur PDF- und DOC-Dateien sind erlaubt")]
    )

    semester = StringField(
        'Semester',
        validators=[Length(max=10, message="Semester darf maximal 10 Zeichen lang sein")]
    )

    linked_in_url = StringField(
        'LinkedIn-Profil',
        validators=[Length(max=500, message="LinkedIn-Profil-Link darf maximal 500 Zeichen lang sein")]
    )

    bio_text = StringField(
        'Biografie',
        validators=[Length(max=500, message="Biografie darf maximal 500 Zeichen lang sein")]
    )

class CompanyProfile(FlaskForm):
    company_name = StringField(
        'Unternehmensname',
        validators=[DataRequired(message="Unternehmensname ist erforderlich")]
    )

    industry = StringField(
        'Branche des Unternehmens',
        validators=[DataRequired(message="Unternehmensbranche ist erforderlich")]
    )

    website_url = StringField(
        'Webseite',
        validators=[Length(max=500, message="Webseiten-Link darf maximal 500 Zeichen lang sein")]
    )

    company_description = StringField(
        'Über das Unternehmen',
        validators=[Length(max=500,message="Unternehmensbeschreibung darf maximal 500 Zeichen lang sein")]
    )

    avatar = FileField(
        'Profilbild',
        validators=[FileAllowed(['jpg', 'png'], message="Nur JPG- und PNG-Dateien sind erlaubt")]
    )

class EditCompanyProfile(FlaskForm):
    company_name = StringField(
        'Unternehmensname',
        validators=[DataRequired(message="Unternehmensname ist erforderlich")]
    )

    industry = StringField(
        'Branche des Unternehmens',
        validators=[DataRequired(message="Unternehmensbranche ist erforderlich")]
    )

    website_url = StringField(
        'Webseite',
        validators=[Length(max=500, message="Webseiten-Link darf maximal 500 Zeichen lang sein")]
    )

    company_description = StringField(
        'Über das Unternehmen',
        validators=[Length(max=500,message="Unternehmensbeschreibung darf maximal 500 Zeichen lang sein")]
    )

    avatar = FileField(
        'Profilbild',
        validators=[FileAllowed(['jpg', 'png'], message="Nur JPG- und PNG-Dateien sind erlaubt")]
    )
