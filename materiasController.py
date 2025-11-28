import sqlite3
import db as dbLibrary
from models import *

def agregarMateria(materia):
    try:
        with dbLibrary.conectar() as db:
            cursor = db.cursor()
            cursor.execute("INSERT INTO materias(id, nombre) VALUES (?, ?, ?)", (materia.id, materia.nombre))
            db.commit()
            print("Materia añadida con éxito")
    except sqlite3.IntegrityError:
        print("id duplicado, esa materia ya existe")

def listarMaterias():
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM materias")
        return cursor.fetchall()

def buscarMateria(filtro):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM materias WHERE id LIKE ? OR nombre LIKE ?", (f"%{filtro}%", f"%{filtro}%"))
        return cursor.fetchall()
    

def actualizarMateria(id, nombre):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("UPDATE materias SET id = ?, nombre = ? WHERE id = ?", (id, nombre))
        db.commit()
        print("materia actualizada")

def  borrarMateria(id):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("DELETE FROM materias WHERE id = ?", (id))
        db.commit()
    print("Materia eliminada.")