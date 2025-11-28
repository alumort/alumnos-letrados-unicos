import sqlite3

def conectar():
    return sqlite3.connect("estudiantes.db")

def crearTablas():
    with conectar() as db:
        cursor = db.cursor()
        cursor.executescript("""
CREATE TABLE IF NOT EXISTS estudiantes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT,
  apellido TEXT,
  dni INTEGER
);

CREATE TABLE IF NOT EXISTS materias (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT
);

CREATE TABLE IF NOT EXISTS calificaciones (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  estudiante_id INTEGER,
  materia_id INTEGER,
  nota REAL,
  FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
  FOREIGN KEY (materia_id) REFERENCES materias(id)
);""")

def obtenerPromedio():
    with conectar() as db:
        cursor = db.cursor()
        cursor.executescript("""
        SELECT estudiante_id, materia_id, avg (nota) FROM calificaciones
                             """)