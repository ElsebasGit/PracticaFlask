from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la Base de Datos (SQLite)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///videojuegos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# --- MODELO DE DATOS ---
class Videojuego(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    plataforma = db.Column(db.String(50), nullable=False)
    precio = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "plataforma": self.plataforma,
            "precio": self.precio
        }


# Crear la base de datos al arrancar
with app.app_context():
    db.create_all()


# --- ENDPOINTS API REST ---

# 1. GET: Obtener todos los videojuegos
@app.route('/videojuegos', methods=['GET'])
def get_videojuegos():
    lista_juegos = Videojuego.query.all()
    return jsonify([juego.to_dict() for juego in lista_juegos]), 200


# 2. GET: Obtener un videojuego por ID
@app.route('/videojuegos/<int:id>', methods=['GET'])
def get_videojuego(id):
    juego = Videojuego.query.get_or_404(id)
    return jsonify(juego.to_dict()), 200


# 3. POST: Crear un nuevo videojuego
@app.route('/videojuegos', methods=['POST'])
def create_videojuego():
    data = request.get_json()

    if not data or 'titulo' not in data:
        return jsonify({"error": "Datos insuficientes"}), 400

    nuevo_juego = Videojuego(
        titulo=data['titulo'],
        plataforma=data['plataforma'],
        precio=data['precio']
    )
    db.session.add(nuevo_juego)
    db.session.commit()

    return jsonify(nuevo_juego.to_dict()), 201


# 4. PUT: Actualizar un videojuego existente
@app.route('/videojuegos/<int:id>', methods=['PUT'])
def update_videojuego(id):
    juego = Videojuego.query.get_or_404(id)
    data = request.get_json()

    juego.titulo = data.get('titulo', juego.titulo)
    juego.plataforma = data.get('plataforma', juego.plataforma)
    juego.precio = data.get('precio', juego.precio)

    db.session.commit()
    return jsonify(juego.to_dict()), 200


# 5. DELETE: Eliminar un videojuego
@app.route('/videojuegos/<int:id>', methods=['DELETE'])
def delete_videojuego(id):
    juego = Videojuego.query.get_or_404(id)
    db.session.delete(juego)
    db.session.commit()
    return jsonify({"mensaje": "Videojuego eliminado correctamente"}), 200


if __name__ == '__main__':
    app.run(debug=True)
