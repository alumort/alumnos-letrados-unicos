class Estudiante:
    def __init__(self, id, nombre, apellido, dni):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.dni = dni

class Materia:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre

class Calificacion:
    def __init__(self, id, estudiante_id, materia_id, nota):
        self.id = id
        self.estudiante_id = estudiante_id
        self.materia_id = materia_id
        self.nota = nota