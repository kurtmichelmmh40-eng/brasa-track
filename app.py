from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///brasa.db'
db = SQLAlchemy(app)

class Plato(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50), nullable=False)
    cantidad = db.Column(db.Integer, default=0)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    brasa = db.session.query(db.func.sum(Plato.cantidad)).filter_by(tipo='1/4 brasa').scalar() or 0
    tequeños = db.session.query(db.func.sum(Plato.cantidad)).filter_by(tipo='tequeños').scalar() or 0
    return render_template('index.html', brasa=brasa, tequeños=tequeños)

@app.route('/update', methods=['POST'])
def update():
    data = request.json
    tipo = data['tipo']
    cantidad = data['cantidad']
    nuevo = Plato(tipo=tipo, cantidad=cantidad)
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
