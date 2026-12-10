from flask import Blueprint, render_template, abort, request, jsonify

bp = Blueprint('stellen', __name__)

#Testdaten, um die Business Logik auszutesten. Werden später durch echte Datenbankeinnträge ersetzt.
STELLEN = [
    {'id': 1, 'titel': 'Praktikum Data Analytics', 'firma': 'Muster GmbH',
     'location': 'Berlin', 'beschreibung': 'Dashboards und Datenanalyse im Vertrieb.'},
    {'id': 2, 'titel': 'Praktikum Marketing', 'firma': 'Beispiel AG',
     'location': 'Hamburg', 'beschreibung': 'Mitarbeit an Social-Media-Kampagnen.'},
]

def stellen_filtern(gewaehlte_orte):
    if not gewaehlte_orte:
        return STELLEN
    ergebnis = []
    for s in STELLEN:
        if s['location'] in gewaehlte_orte:
            ergebnis.append(s)
    return ergebnis

@bp.route('/')
def index():
    orte = []
    for s in STELLEN:
        if s['location'] not in orte:
            orte.append(s['location'])
    orte.sort()
    gewaehlte_orte = request.args.getlist('location')
    stellen = stellen_filtern(gewaehlte_orte)
    return render_template('index.html', stellen=stellen, orte=orte, gewaehlte_orte=gewaehlte_orte)

@bp.route('/stellen/<int:stelle_id>')
def detail(stelle_id):
    for stelle in STELLEN:
        if stelle['id'] == stelle_id:
            return render_template('stelle_detail.html', stelle=stelle)
    abort(404)

@bp.route('/api/stellen/')
def api_stellen():
    gewaehlte_orte = request.args.getlist('location')
    #return jsonify(STELLEN)
    return jsonify(stellen_filtern(gewaehlte_orte))

@bp.route('/api/stellen/<int:stelle_id>')
def api_stelle(stelle_id):
    for stelle in STELLEN:
        if stelle['id'] == stelle_id:
            return jsonify(stelle)
    return jsonify({'fehler': 'Stelle nicht gefunden'}), 404