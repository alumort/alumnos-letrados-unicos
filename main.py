import sqlite3
import db as dbLibrary
from db import obtenerPromedio
from models import *
from materiasController import agregarMateria, listarMaterias, buscarMateria
from estudiantesController import agregarEstudiante, listarEstudiantes, buscarEstudiante
from calificacionesController import agregarCalificacion, listarCalificaciones, buscarCalificacion

def menu():
    while True:
        print("***Alumnos Letrados Únicos (ALU)***")
        print("1. Agregar materia")
        print("2. Ver materias")
        print("3. Buscar materia")
        print("4. Agregar estudiante")
        print("5. Ver estudiantes")
        print("6. buscar estudiantes")
        print("7. Registrar calificación")
        print("8. Ver calificaciones")
        print("9. Ver promedios")
        print("10. salir")

        opcion = input()
        if opcion in "12345678910":
            return opcion
        elif opcion == "10":
            pass
        else:
            print("no es una opcion valida")

        if opcion == 1:
            datos = [ input("id Materia = "), input("nombre materia: ")]
            materia = Materia(*datos)
            agregarMateria(materia)

        elif opcion == 2:
            for materia in listarMaterias():
                print(materia)
        
        elif opcion == 3:
            f = input("buscar materia por id o nombre")
            for materia in buscarMateria(f):
                print(materia)
        
        elif opcion == 4:
            datos = [ input("id estudiante = "), input("nombre estudiante: "), input("apellido estudiante: "), input("dni estudiante: ")]
            estudiante = Estudiante(*datos)
            agregarEstudiante(estudiante)

        elif opcion == 5:
            for estudiante in listarMaterias():
                print(estudiante)
        
        elif opcion == 6:
            f = input("buscar materia por id o nombre")
            for estudiante in buscarMateria(f):
                print(estudiante)

        elif opcion == 7:
            estudiante_id = input("id del estudiante: ")
            materia_id = input("id de la materia: ")
            nota = int(input("nota: "))
            agregarCalificacion(estudiante_id, materia_id, nota)

        elif opcion == 8:
            for calificacion in listarCalificaciones():
                print(calificacion)

        elif opcion == 9:
            for estudiante_id in obtenerPromedio():
                print("avg (nota)")

        elif opcion == 10:
            print("adios :3")
            break
        

def main():
    dbLibrary.crearTablas()
    menu()
if __name__ == "__main__":
    main()
