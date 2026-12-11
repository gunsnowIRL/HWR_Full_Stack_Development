from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from db import db, JobPosts, StudyProgram
from forms import JobPostForm

bp = Blueprint('stellen_verwalten', __name__, url_prefix='/unternehmen/stellen')

@bp.route('/')
@login_required
def meine_stellen():
    if current_user.role != 'company':
        abort(403)

    aktive_stellen = JobPosts.query.filter_by(
        company_id=current_user.id,
        status='active'
    ).all()

    archivierte_stellen = JobPosts.query.filter_by(
        company_id=current_user.id,
        status='archived'
    ).all()

    return render_template(
        'meine_stellen.html',
        aktive_stellen=aktive_stellen,
        archivierte_stellen=archivierte_stellen
    )    
    
@bp.route('/neu', methods=['GET', 'POST'])
@login_required
def stellen_erstellen():
    if current_user.role != 'company':
        abort(403)

    form = JobPostForm()
    form.study_program_id.choices = [(sp.id, sp.name) for sp in StudyProgram.query.all()]

    if form.validate_on_submit():
        neue_stelle = JobPosts(
            title=form.title.data,
            company_id=current_user.id,
            location=form.location.data,
            description=form.description.data,
            salary=form.salary.data,
            duration_months=form.duration_months.data,
            study_program_id=form.study_program_id.data,
            requirements=form.requirements.data,
            employment_type=form.employment_type.data,
            website_link=form.website_link.data,
            status='active'
        )

        db.session.add(neue_stelle)
        db.session.commit()

        flash('Stellenanzeige erfolgreich erstellt.', 'success')

        return redirect(url_for('stellen_verwalten.meine_stellen'))
    print("Formularfehler:", form.errors)
    return render_template('stellen_erstellen.html', form=form)

@bp.route('/<int:stellen_id>/bearbeiten', methods=['GET', 'POST'])
@login_required
def stellen_bearbeiten(stellen_id):
    if current_user.role != 'company':
        abort(403)

    stelle = JobPosts.query.filter_by(id=stellen_id, company_id=current_user.id).first_or_404()
    form = JobPostForm(obj=stelle)
    form.study_program_id.choices = [(sp.id, sp.name) for sp in StudyProgram.query.all()]
    if form.validate_on_submit():
        stelle.title = form.title.data
        stelle.description = form.description.data
        stelle.location = form.location.data
        stelle.salary = form.salary.data
        stelle.duration_months = form.duration_months.data
        stelle.study_program_id = form.study_program_id.data
        stelle.requirements = form.requirements.data
        stelle.employment_type = form.employment_type.data
        stelle.website_link = form.website_link.data
        db.session.commit()
        flash('Stellenanzeige erfolgreich aktualisiert.', 'success')
        return redirect(url_for('stellen_verwalten.meine_stellen'))

    return render_template('stellen_bearbeiten.html', form=form, stellen_id=stellen_id)

@bp.route('/<int:stellen_id>/archivieren', methods=['POST'])
@login_required
def stellen_archivieren(stellen_id):
    if current_user.role != 'company':
        abort(403)
    stelle = JobPosts.query.filter_by(id=stellen_id, company_id=current_user.id, status='active').first_or_404()
    stelle.status = 'archived' 
    db.session.commit()
    
    flash('Stellenanzeige erfolgreich archiviert.', 'success')
    
    return redirect(url_for('stellen_verwalten.meine_stellen'))

@bp.route('/<int:stellen_id>/wiederherstellen', methods=['POST'])
@login_required
def stellen_wiederherstellen(stellen_id):
    if current_user.role != 'company':
        abort(403)
    stelle = JobPosts.query.filter_by(id=stellen_id, company_id=current_user.id, status='archived').first_or_404()
    stelle.status = 'active' 
    db.session.commit()
    
    flash('Stellenanzeige erfolgreich wiederhergestellt.', 'success')
    
    return redirect(url_for('stellen_verwalten.meine_stellen'))
