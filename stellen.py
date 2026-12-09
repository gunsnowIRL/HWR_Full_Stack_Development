from flask import Blueprint, render_template, abort, request, jsonify
from db import db, JobPosts

bp = Blueprint('stellen', __name__)

#Testdaten, um die Business Logik auszutesten. Werden später durch echte Datenbankeinnträge ersetzt.
STELLEN = [
    {'id': 1, 'titel': 'Praktikum Fotografie', 'firma': 'Test GmbH',
     'ort': 'Berlin', 'beschreibung': 'Probieren von Proben.'},
    {'id': 2, 'titel': 'Praktikum Modelling', 'firma': 'RateMal AG',
     'ort': 'Hamburg', 'beschreibung': 'Testen von Tests.'},
]

def stellen_filtern(gewaehlte_orte):
    if not gewaehlte_orte:
        return STELLEN
    ergebnis = []
    for s in STELLEN:
        if s['ort'] in gewaehlte_orte:
            ergebnis.append(s)
    return ergebnis

@bp.route('/')
def index():
    orte = []
    for s in STELLEN:
        if s['ort'] not in orte:
            orte.append(s['ort'])
    orte.sort()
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
    return jsonify(stellen_filtern(gewaehlte_orte))

#hier holen wir die Daten jetzt aus der DB, statt aus dem Beispieldatensatz
@bp.route('/api/stellen/<int:stelle_id>')
def api_stelle(stelle_id):
    stelle = db.session.get(JobPosts, stelle_id)
    if stelle is None:
        return jsonify({'fehler': 'Stelle nicht gefunden'}), 404
    return jsonify(stelle.to_dict())