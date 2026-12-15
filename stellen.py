from flask import Blueprint, render_template, abort, request, jsonify
from db import db, JobPosts, LikedJobPosts
from flask_login import current_user
from forms import FavoriteForm

bp = Blueprint('stellen', __name__)

def stellen_filtern(orte=None, arten=None, studiengaenge=None, suchbegriff=''):
    abfrage = db.select(JobPosts).where(JobPosts.status == 'active')
    if orte:
        abfrage = abfrage.where(JobPosts.location.in_(orte))
    if arten:
        abfrage = abfrage.where(JobPosts.employment_type.in_(arten))
    if studiengaenge:
        abfrage = abfrage.where(JobPosts.study_program_id.in_(studiengaenge))
    if suchbegriff:
        abfrage = abfrage.where(db.or_(
            JobPosts.title.contains(suchbegriff, autoescape=True),
            JobPosts.description.contains(suchbegriff, autoescape=True),
            JobPosts.location.contains(suchbegriff, autoescape=True),
        ))
    return db.session.execute(abfrage).scalars().all()

def filter_aus_anfrage():
    return {
        'orte': request.args.getlist('location'),
        'arten': request.args.getlist('employment_type'),
        'studiengaenge': request.args.getlist('study_program', type=int),
        'suchbegriff': request.args.get('q', '').strip(),
    }

@bp.route('/')
def index():
    alle = stellen_filtern()
    orte = sorted({s.location for s in alle})
    arten = sorted({s.employment_type for s in alle})
    studiengaenge = sorted({s.study_program for s in alle}, key=lambda sp: sp.name)
    gewaehlt = filter_aus_anfrage()
    stellen = stellen_filtern(**gewaehlt)
    return render_template('index.html', stellen=stellen, orte=orte, arten=arten, studiengaenge=studiengaenge, gewaehlt=gewaehlt)

@bp.route('/stellen/<int:stelle_id>')
def detail(stelle_id):
    stelle = db.session.get(JobPosts, stelle_id)
    if stelle is None or stelle.status != 'active':
        abort(404)

    favorite_form = FavoriteForm()
    is_favorite = False
    if current_user.is_authenticated and current_user.role == 'student':
        favorite = LikedJobPosts.query.filter_by(student_id=current_user.id, job_post_id=stelle.id).first()
        if favorite:
            is_favorite = True
    
    return render_template('stelle_detail.html', stelle=stelle, favorite_form=favorite_form, is_favorite=is_favorite)

@bp.route('/api/stellen/')
def api_stellen():
    return jsonify([s.to_dict() for s in stellen_filtern(**filter_aus_anfrage())])

#hier holen wir die Daten jetzt aus der DB, statt aus dem Beispieldatensatz
@bp.route('/api/stellen/<int:stelle_id>')
def api_stelle(stelle_id):
    stelle = db.session.get(JobPosts, stelle_id)
    if stelle is None or stelle.status != 'active':
        return jsonify({'fehler': 'Stelle nicht gefunden'}), 404
    return jsonify(stelle.to_dict())