from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, EmailField, FloatField, IntegerField, TextAreaField, ValidationError
from wtforms.validators import DataRequired, NumberRange,  Email, Length, Optional
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, SubmitField, SelectField, EmailField, ValidationError
from wtforms.validators import DataRequired, Email, Length, Optional, Regexp, EqualTo
from db import User
from wtforms import HiddenField

#Informiert u.a hier (bezüglich der Registrationform und Loginform): https://flask.palletsprojects.com/en/stable/patterns/wtforms/ ;
# https://wtforms.readthedocs.io/en/2.3.x/validators/ ; https://flask-wtf.readthedocs.io/en/1.0.x/api/
class StudentRegistrationForm(FlaskForm):
    email = EmailField(
        'E-Mail-Adresse', 
        validators = [DataRequired(message="E-Mail-Adresse ist erforderlich"), 
                      Email(message="Ungültige E-Mail-Adresse")]
    )

    password = PasswordField(
            'Passwort', 
            validators = [DataRequired(message="Passwort ist erforderlich"), 
                          Length(min=8, max=20, message="Passwort muss mindestens 8 und maximal 20 Zeichen lang sein"),
                          Regexp(
                            '^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$',
                            message="Passwort muss mindestens eine Zahl enthalten."
                          )]
        )
    
    confirm_password= PasswordField(
            'Passwort', 
            validators = [DataRequired(message="Passwort bestätigen"),
                          EqualTo('password',message="Die beiden Passwörter müssen übereinstimmen!")
            ]
    ) 
                          
    username = StringField(
        'Vor- und Nachname',
        validators=[DataRequired(message="Vor- und Nachname ist erforderlich")]
    )
    
    submit_bttn = SubmitField('Registrieren')

    def validate_email(self, email):
        email=email.data.strip()
        if User.query.filter_by(email=email).first(): #erste email ist Spalte in der db, zweite ist Variable mit Eingabe aus dem Formular; first--> erster Treffer als Objekt zurückgeben, wenn es existiert, sonst None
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
    
    confirm_password= PasswordField(
                'Passwort', 
                validators = [DataRequired(message="Passwort bestätigen"),
                              EqualTo('password',message="Die beiden Passwörter müssen übereinstimmen!")
                ]
        ) 

    company_name = StringField(
        'Firmenname',
        validators=[DataRequired(message="Firmenname ist erforderlich")]
    )

    submit_bttn = SubmitField('Registrieren')

    def validate_email(self, email):
        email=email.data.strip()
        if User.query.filter_by(email=email).first(): #erste email ist Spalte in der db, zweite ist Variable mit Eingabe aus dem Formular; first--> erster Treffer als Objekt zurückgeben, wenn es existiert, sonst None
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

    phone_number = StringField(
        'Telefonnummer',
        validators=[Length(max=20, message="Telefonnummer darf maximal 20 Zeichen lang sein")]
    )

    email = EmailField(
        'E-Mail-Adresse', 
        validators = [DataRequired(message="E-Mail-Adresse ist erforderlich"), 
                      Email(message="Ungültige E-Mail-Adresse")]
    )
    # Informiert u.a hier: https://wtforms.readthedocs.io/en/2.3.x/fields/#wtforms.fields.SelectField
    study_program_id = SelectField(
           'Studiengang',
            coerce=int, 
            validators=[DataRequired(message="Bitte wählen Sie einen Studiengang aus")]
        )

    semester = StringField(
        'Semester',
        validators=[Length(max=10, message="Semester darf maximal 10 Zeichen lang sein")]
    )
    # Informiert u.a hier (bezüglich Avatar und Dokumente hochladen): https://flask-wtf.readthedocs.io/en/1.2.x/form/ ;
    # https://blog.miguelgrinberg.com/post/handling-file-uploads-with-flask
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
    
    study_program_id = SelectField(
        'Studiengang',
        coerce=int, 
        validators=[DataRequired(message="Bitte wählen Sie einen Studiengang aus")]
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
        validators=[Length(max=500, message="LinkedIn-Profil darf maximal 500 Zeichen lang sein")]
    )

    bio_text = StringField(
        'Biografie',
        validators=[Length(max=500, message="Biografie darf maximal 500 Zeichen lang sein")]
    )

class ApplyForm(FlaskForm):
    submit_bttn = SubmitField('Bewerbung absenden')

class ChangeStatusForm(FlaskForm):
    status = HiddenField()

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
        validators=[Optional()]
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
    
class JobPostForm(FlaskForm): # Formular für die Erstellung von Stellenanzeigen
    title = StringField(
        'Titel der Stellenanzeige',
        validators=[DataRequired(message="Titel erforderlich")]
    )

    description = TextAreaField(
        'Beschreibung der Stellenanzeige',
        validators=[DataRequired(message="Beschreibung erforderlich")]
    )

    requirements = TextAreaField(
        'Anforderungen an Bewerber',
        validators=[DataRequired(message="Anforderungen erforderlich")]
    )
        
    employment_type = SelectField( #voerst ausgelassen, da tbd
            'Art der Anstellung',
            choices=[( 'Pflichtpraktikum'), ( 'Freiwilliges Praktikum')],
            validators=[DataRequired(message="Bitte wählen Sie eine Art der Anstellung aus")]
        )
        
    salary = FloatField(
        'Gehalt',
        validators=[DataRequired(message="Gehalt erforderlich")]
    )
        
    duration_months = IntegerField(
        'Dauer der Anstellung in Monaten',
        validators=[DataRequired(message="Dauer des Praktikums erforderlich")]
    )   
        
    study_program_id = SelectField(
    'Studiengang',
    coerce=int,
    validators=[DataRequired(message="Bitte wählen Sie einen Studiengang aus")]
    )
        
    website_link = StringField(
        'Link zur Stellenanzeige',
        validators=[Optional()]
    )
        
    location = StringField(
        'Ort der Anstellung',
        validators=[DataRequired(message="Ort erforderlich")]
    )
        
    submit_bttn = SubmitField('Stellenanzeige erstellen')


class FavoriteForm(FlaskForm):
    pass
