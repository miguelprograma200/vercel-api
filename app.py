from flask import Flask, jsonify
import pymysql
import os
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)

# 🔌 CONEXIÓN MYSQL
def connect_to_db():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT")),
        cursorclass=pymysql.cursors.Cursor
    )

@app.route("/", methods=["GET"])
def home():
    return {"mensaje": "API funcionando "}


# =========================
# 🔍 OBTENER CLIENTES
# =========================
@app.route('/clientes', methods=['GET'])
def get_clientes():
    conn = connect_to_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT id_usuario, nombre, apellido, email, telefono
        FROM usuarios
        WHERE eliminado = 0
    """)

    clientes = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify(clientes)

# =========================
# 🔍 OBTENER CLIENTE POR ID
# =========================
@app.route('/clientes/<int:id_usuario>', methods=['GET'])
def get_cliente(id_usuario):
    conn = connect_to_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT id_usuario, nombre, apellido, email, telefono
        FROM usuarios
        WHERE id_usuario = %s AND eliminado = 0
    """, (id_usuario,))

    cliente = cur.fetchone()

    cur.close()
    conn.close()

    return jsonify(cliente if cliente else {"mensaje": "Cliente no encontrado"})



# =========================
# 🚀 RUN
# =========================
if __name__ == '__main__':
    app.run(debug=True)