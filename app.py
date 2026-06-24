from flask import Flask, render_template, jsonify, request
import json
import os


app = Flask(__name__)

FIXTURE_FILE = 'data/fixture.json'


def cargar_fixture():
    with open(FIXTURE_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def guardar_fixture(data):
    with open(FIXTURE_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/fixture')
def fixture():
    return jsonify(cargar_fixture())


@app.route('/api/resultado', methods=['POST'])
def guardar_resultado():

    data = request.json

    fixture = cargar_fixture()

    for partido in fixture['partidos']:

        if partido['id'] == data['id']:
            partido['goles_local'] = data['goles_local']
            partido['goles_visitante'] = data['goles_visitante']

    guardar_fixture(fixture)

    return jsonify({'ok': True})


if __name__ == '__main__':
    app.run(debug=True)