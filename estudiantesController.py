import sqlite3
import db as dbLibrary
from models import *


def agregarEstudiante(estudiante):
    try:
        with dbLibrary.conectar() as db:
            cursor = db.cursor()
            cursor.execute("INSERT INTO estudiantes(id, nombre, apellido, dni) VALUES (?, ?, ?, ?)", (estudiante.id, estudiante.nombre, estudiante.apellido, estudiante.dni))
            db.commit()
            print("Estudiante añadido con éxito")
    except sqlite3.IntegrityError:
        print("id duplicado, ese estudiante ya existe")

def listarEstudiantes():
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM estudiantes")
        return cursor.fetchall()
    

def buscarEstudiante(filtro):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM estudiantes WHERE id LIKE ? OR dni LIKE ?", (f"%{filtro}%", f"%{filtro}%"))
        return cursor.fetchall()
    

def actualizarEstudiante(id, nombre, apellido, dni):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("""UPDATE estudiante 
                       SET id = COALESCE(?, id), 
                       nombre = COALESCE(?, nombre), 
                       apellido =COALESCE(?, apellido), 
                       dni = COALESCE(?, dni), 
                       WHERE id = ?""",
                        (id, nombre, apellido, dni))
        db.commit()
        print("estudiante actualizado")

def  borrarEstudiante(id):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("DELETE FROM estudiantes WHERE id = ?", (id))
        db.commit()
    print("Materia eliminada.")