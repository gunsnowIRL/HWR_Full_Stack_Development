from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from db import db, JobPosts, LikedJobPosts
from forms import FavoriteForm

bp = Blueprint('favorites', __name__)

@bp.route('/favorites')
@login_required
def my_favorites():
    if current_user.role != 'student':
        abort(403)

    favorites = LikedJobPosts.query.filter_by(student_id=current_user.id).all()
    form = FavoriteForm()
    return render_template('my_favorites.html', favorites=favorites, form=form)

@bp.route('/favorites/add/<int:job_post_id>', methods=['POST'])
@login_required
def add_favorite(job_post_id):
    if current_user.role != 'student':
        abort(403)

    job_post = db.session.get(JobPosts, job_post_id)
    if not job_post or job_post.status != 'active':
        abort(404)

    form = FavoriteForm()
    if form.validate_on_submit():

        exsisting_favorite = LikedJobPosts.query.filter_by(student_id=current_user.id, job_post_id=job_post_id).first()
        if not exsisting_favorite:
            favorite = LikedJobPosts(student_id=current_user.id, job_post_id=job_post_id)
            db.session.add(favorite)
            db.session.commit()
            flash('Die Stellenanzeige wurde zu Ihren Favoriten hinzugefügt.', 'success')

    return redirect(url_for('stellen.detail', stelle_id=job_post_id))

@bp.route('/favorites/remove/<int:job_post_id>', methods=['POST'])
@login_required
def remove_favorite(job_post_id):
    if current_user.role != 'student':
        abort(403)

    form = FavoriteForm()
    if form.validate_on_submit():
        favorite = LikedJobPosts.query.filter_by(student_id=current_user.id, job_post_id=job_post_id).first()
        if favorite:
            db.session.delete(favorite)
            db.session.commit()
            flash('Die Stellenanzeige wurde aus Ihren Favoriten entfernt.', 'success')

    return redirect(url_for('favorites.my_favorites'))