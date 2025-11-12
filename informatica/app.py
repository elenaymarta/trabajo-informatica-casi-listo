from flask import Flask, render_template
from flask import Flask, render_template 
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('basedata.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    rows = conn.execute('''
        SELECT 
            estudiante.id,
            estudiante.nombre,
            estudiante.apellido,
            estudiante.imagenes,
            cursos.nombre AS nombre_curso
        FROM estudiante
        INNER JOIN cursos ON estudiante.curso_id = cursos.curso_id
    ''').fetchall()
    conn.close()
    return render_template('index.html', rows=rows)

if __name__ == '__main__':
    app.run(debug=True)