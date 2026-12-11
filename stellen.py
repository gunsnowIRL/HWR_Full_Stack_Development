from flask import Blueprint, render_template, abort, request, jsonify
from db import db, JobPosts

bp = Blueprint('stellen', __name__)

#könnte man auch mittels SQLAlchelmy filtern
def stellen_filtern(gewaehlte_orte):
    abfrage = db.select(JobPosts)
    if gewaehlte_orte:
        abfrage = abfrage.where(JobPosts.ort.in_(gewaehlte_orte))
    return db.session.execute(abfrage).scalars().all()

@bp.route('/')
def index():
    orte = db.session.execute(db.select(JobPosts.ort).distinct().order_by(JobPosts.ort)).scalars().all()
    gewaehlte_orte = request.args.getlist('ort')
    stellen = stellen_filtern(gewaehlte_orte)
    return render_template('index.html', stellen=stellen, orte=orte, gewaehlte_orte=gewaehlte_orte)

@bp.route('/stellen/<int:stelle_id>')
def detail(stelle_id):
    stelle = db.session.get(JobPosts, stelle_id)
    if stelle is None:
        abort(404)
    return render_template('stelle_detail.html', stelle=stelle)

@bp.route('/api/stellen/')
def api_stellen():
    gewaehlte_orte = request.args.getlist('ort')
    #return jsonify(STELLEN)
    return jsonify([s.to_dict() for s in stellen_filtern(gewaehlte_orte)])

#hier holen wir die Daten jetzt aus der DB, statt aus dem Beispieldatensatz
@bp.route('/api/stellen/<int:stelle_id>')
def api_stelle(stelle_id):
    stelle = db.session.get(JobPosts, stelle_id)
    if stelle is None:
        return jsonify({'fehler': 'Stelle nicht gefunden'}), 404
    return jsonify(stelle.to_dict())