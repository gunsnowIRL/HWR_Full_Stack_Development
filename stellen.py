from flask import Blueprint, render_template, abort

bp = Blueprint('stellen', __name__)

#Testdaten, um die Business Logik auszutesten. Werden später durch echte Datenbankeinnträge ersetzt.
STELLEN = [
    {'id': 1, 'titel': 'Praktikum Data Analytics', 'firma': 'Muster GmbH',
     'ort': 'Berlin', 'beschreibung': 'Dashboards und Datenanalyse im Vertrieb.'},
    {'id': 2, 'titel': 'Praktikum Marketing', 'firma': 'Beispiel AG',
     'ort': 'Hamburg', 'beschreibung': 'Mitarbeit an Social-Media-Kampagnen.'},
]


@bp.route('/')
def index():
    return render_template('index.html', stellen=STELLEN)

@bp.route('/stellen/<int:stelle_id>')
def detail(stelle_id):
    for stelle in STELLEN:
        if stelle['id'] == stelle_id:
            return render_template('stelle_detail.html', stelle=stelle)
    abort(404)