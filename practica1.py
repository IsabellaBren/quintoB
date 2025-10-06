# Herencia en POO

class Persona:
    def __init__(self, nombre, edad, altura):
        self.nombre = nombre
        self.edad = edad 
        self.altura = altura
    
    def hablar(self):
        print("Hola mi nombre es: ", self.nombre)

class Estudiante(Persona):
    def __init__(self, nombre, edad, altura, notas):
        super().__init__(nombre, edad, altura)
        self.notas = notas
    
    def hablar(self):
        print("NO QUIERO HABLAR")
    
        
estudiant1 = Estudiante("Damian", 18, 1.8, 10)
estudiant1.hablar()
