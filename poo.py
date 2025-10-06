class Persona: # Clase padre o Superclase
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    def hablar(self):
        print("Hola me llamo: ",self.nombre)

class Estudiante(Persona): # Subclase o Clase hija
    def __init__(self, nombre, apellido, edad, notas, curso):
        super().__init__(nombre, apellido, edad)
        self.notas = notas
        self.curso = curso
        
estudiante1 = Estudiante("Lionel", "Messi", 36, 9, "5B")
estudiante1.hablar()
        