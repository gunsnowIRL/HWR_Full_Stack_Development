from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from db import db, User, Students, JobPosts, Applicants
from forms import ApplyForm, ChangeStatusForm

bp = Blueprint('applications', __name__)


STATUS_LABELS = {
    'pending' : 'offen',
    'invited' : 'eingeladen',
    'rejected' : 'abgelehnt',
}

ALLOWED_TRANSITIONS = {
    'pending': ['invited', 'rejected'],
    'invited': ['rejected'],
    'rejected': [],
}

@bp.route('/apply/<int:job_post_id>', methods=['GET', 'POST'])
@login_required
def apply(job_post_id):

    if current_user.role != 'student':
        abort(403)

    job_post = db.session.get(JobPosts, job_post_id)
    if not job_post or job_post.status != 'active':
        abort(404)

    student_profile = Students.query.filter_by(user_id=current_user.id).first()
    if not student_profile:
        abort(404)

    existing_application = Applicants.query.filter_by(student_id=current_user.id, job_post_id=job_post.id).first()
    if existing_application:
        flash('Sie haben sich bereits auf diese Stelle beworben.', 'warning')
        return redirect(url_for('applications.my_applications'))

    if not student_profile.documents:
        flash('Bitte laden Sie zuerst Ihren Lebenslauf hoch.', 'warning')
        return redirect(url_for('auth.edit_student_profile', job_post_id=job_post.id))

    form = ApplyForm()
    if form.validate_on_submit():
        new_application = Applicants(
            student_id=current_user.id,
            job_post_id=job_post.id,
            status='pending',
            cv_url=student_profile.documents
        )

        db.session.add(new_application)
        db.session.commit()
        flash('Ihre Bewerbung wurde erfolgreich eingereicht.', 'success')
            
        return redirect(url_for('applications.my_applications'))

    return render_template('apply.html', form=form, job_post=job_post, student=student_profile)

@bp.route('/my_applications')
@login_required
def my_applications():

    if current_user.role != 'student':
         abort(403)

    applications = Applicants.query.filter_by(student_id=current_user.id).all()

    entries = []
    for application in applications:
        company_user = db.session.get(User, application.job_post.company_id)
        entries.append({'application': application, 'company_email': company_user.email})

    return render_template('my_applications.html', entries=entries, status_labels=STATUS_LABELS)
    
@bp.route('/received_applications')
@login_required
def received_applications():

    if current_user.role != 'company':
        abort(403)

    job_posts = JobPosts.query.filter_by(company_id=current_user.id).all()

    entries = []
    for job_post in job_posts:
        for application in job_post.applicants:
            student_user = db.session.get(User, application.student_id)
            entries.append({'application': application, 'student_email': student_user.email})
                   
    form = ChangeStatusForm()
    return render_template('received_applications.html', entries=entries, form=form,
                           status_labels=STATUS_LABELS, allowed_transitions=ALLOWED_TRANSITIONS)

@bp.route('/change_status/<int:application_id>', methods=['POST'])
@login_required
def change_status(application_id):

    if current_user.role != 'company':
        abort(403)

    application = db.session.get(Applicants, application_id)
    if not application:
        abort(404)

    if application.job_post.company_id != current_user.id:
        abort(403)

    form = ChangeStatusForm()
    if form.validate_on_submit():
        new_status = form.status.data
        if new_status in ALLOWED_TRANSITIONS.get(application.status, []):
            application.status = new_status
            db.session.commit()
            flash('Status geändert: ' + STATUS_LABELS[new_status] + '.', 'success')
        else: 
          flash ('Ungültiger Statuswechsel.', 'danger')
    else:
        flash('Der Status konnte nicht geändert werden.', 'danger')

    return redirect(url_for('applications.received_applications'))

