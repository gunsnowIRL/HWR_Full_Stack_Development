from flask import Blueprint, render_template

bp = Blueprint('stellen', __name__)

# Testdaten, um die Business Logik auszutesten. Werden später durch echte Datenbankeinnträge ersetzt.
STELLEN = [
    {'id': 1, 'titel': 'Praktikum Data Analytics', 'firma': 'Muster GmbH',
     'ort': 'Berlin', 'beschreibung': 'Dashboards und Datenanalyse im Vertrieb.'},
    {'id': 2, 'titel': 'Praktikum Marketing', 'firma': 'Beispiel AG',
     'ort': 'Hamburg', 'beschreibung': 'Mitarbeit an Social-Media-Kampagnen.'},
]


@bp.route('/')
def index():
    return render_template('index.html', stellen=STELLEN)