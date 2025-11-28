import sqlite3
import db as dbLibrary
from models import *


def agregarCalificacion(estudiante_id, materia_id):
    calificacion = Calificacion(estudiante_id, materia_id)
    try:
        with dbLibrary.conectar() as db:
            cursor = db.cursor()
            cursor.execute("INSERT INTO calificaciones(id, estudiante_id, materia_id, nota) VALUES (?, ?, ?, ?)", (calificacion.id, calificacion.estudiante_id, calificacion.materia_id, calificacion.nota))
            db.commit()
            print("Calificación añadida con éxito")
    except sqlite3.IntegrityError:
        print("id duplicado, esa calificación ya existe")


def listarCalificaciones():
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("""SELECT calificaciones.id, materia.nombre, estudiante.nombre, estudiante.apellido, estudiante.dni
                       FROM calificaciones c
                       JOIN materias ON c.materia_id
                       JOIN estudiantes ON c.estudiantes_id""")
        return cursor.fetchall()


def buscarCalificacion(filtro):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM calificaciones WHERE id LIKE ? OR estudiante_id LIKE ? OR materia_id LIKE ?", (f"%{filtro}%", f"%{filtro}%", f"%{filtro}%"))
        return cursor.fetchall()
    

def actualizarCalificacion(id, estudiante_id, materia_id, nota):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("UPDATE calificaciones SET id = ?, estudiante_id = ?, materia_id = ?, nota = ? WHERE id = ?", (id, estudiante_id, materia_id, nota))
        db.commit()
        print("calificacion actualizada")

def  borrarCalificacion(id):
    with dbLibrary.conectar() as db:
        cursor = db.cursor()
        cursor.execute("DELETE FROM calificaciones WHERE id = ?", (id))
        db.commit()
    print("Calificacion eliminada.")