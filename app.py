
import sqlite3
from flask import Flask, jsonify, render_template, request, g, redirect, url_for

DATABASE = 'database.db'

app = Flask(__name__)
app.config.from_object(__name__)

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(app.config['DATABASE'])
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            anio INTEGER,
            disponible BOOLEAN NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            correo TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS prestamos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_libro INTEGER NOT NULL,
            id_usuario INTEGER NOT NULL,
            fecha_prestamo TEXT NOT NULL,
            fecha_devolucion TEXT,
            FOREIGN KEY (id_libro) REFERENCES libros (id),
            FOREIGN KEY (id_usuario) REFERENCES usuarios (id)
        );
    """)
    conn.commit()
    print("Initialized the database.")

# Initialize database on startup
with app.app_context():
    init_db()

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/libros', methods=['GET', 'POST'])
def libros():
    if request.method == 'POST':
        titulo = request.form['titulo']
        autor = request.form['autor']
        anio = request.form['anio']
        
        query_db('INSERT INTO libros (titulo, autor, anio) VALUES (?, ?, ?)', [titulo, autor, anio])
        get_db().commit()

    libros = query_db('SELECT * FROM libros')
    return render_template('libros.html', libros=libros)

@app.route('/libros/delete/<int:id>')
def delete_libro(id):
    query_db('DELETE FROM libros WHERE id = ?', [id])
    get_db().commit()
    return libros()

@app.route('/libros/update/<int:id>', methods=['GET', 'POST'])
def update_libro(id):
    libro = query_db('SELECT * FROM libros WHERE id = ?', [id], one=True)

    if request.method == 'POST':
        titulo = request.form['titulo']
        autor = request.form['autor']
        anio = request.form['anio']
        disponible = 'disponible' in request.form

        query_db('UPDATE libros SET titulo = ?, autor = ?, anio = ?, disponible = ? WHERE id = ?', [titulo, autor, anio, disponible, id])
        get_db().commit()
        return libros()

    return render_template('update_libro.html', libro=libro)

@app.route('/prestamos', methods=['GET', 'POST'])
def prestamos():
    if request.method == 'POST':
        id_libro = request.form['id_libro']
        id_usuario = request.form['id_usuario']
        fecha_prestamo = request.form['fecha_prestamo']
        
        query_db('INSERT INTO prestamos (id_libro, id_usuario, fecha_prestamo) VALUES (?, ?, ?)', [id_libro, id_usuario, fecha_prestamo])
        get_db().commit()

    prestamos = query_db('SELECT * FROM prestamos')
    return render_template('prestamos.html', prestamos=prestamos)

if __name__ == '__main__':
    app.run(debug=True)
