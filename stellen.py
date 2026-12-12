from flask import Blueprint, render_template, abort, request, jsonify
from db import db, JobPosts

bp = Blueprint('stellen', __name__)

def stellen_filtern(gewaehlte_orte):
    alle = db.session.execute(db.select(JobPosts).where(JobPosts.status == 'active')).scalars().all()
    if not gewaehlte_orte:
        return alle
    ergebnis = []
    for s in alle:
        if s.location in gewaehlte_orte:
            ergebnis.append(s)
    return ergebnis

@bp.route('/')
def index():
    orte = []
    for s in stellen_filtern([]):
        if s.location not in orte:
            orte.append(s.location)
    orte.sort()
    gewaehlte_orte = request.args.getlist('location')
    stellen = stellen_filtern(gewaehlte_orte)
    return render_template('index.html', stellen=stellen, orte=orte, gewaehlte_orte=gewaehlte_orte)

@bp.route('/stellen/<int:stelle_id>')
def detail(stelle_id):
    stelle = db.session.get(JobPosts, stelle_id)
    if stelle is None or stelle.status != 'active':
        abort(404)
    return render_template('stelle_detail.html', stelle=stelle)

@bp.route('/api/stellen/')
def api_stellen():
    gewaehlte_orte = request.args.getlist('location')
    return jsonify([s.to_dict() for s in stellen_filtern(gewaehlte_orte)])

#hier holen wir die Daten jetzt aus der DB, statt aus dem Beispieldatensatz
@bp.route('/api/stellen/<int:stelle_id>')
def api_stelle(stelle_id):
    stelle = db.session.get(JobPosts, stelle_id)
    if stelle is None or stelle.status != 'active':
        return jsonify({'fehler': 'Stelle nicht gefunden'}), 404
    return jsonify(stelle.to_dict())