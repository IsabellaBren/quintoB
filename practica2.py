#Crea una clase llamada Animal con el atributo nombre y el método hablar, luego crea las subclases Perro y Gato  que respectivamente sobreescriben el método hablar para decir guau/miau.

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        print("Ruido de animal")

class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre)
        self.raza = raza
    
    def hablar(self):
        print("Guau")

class Gato(Animal):
    def __init__(self, nombre,color):
        super().__init__(nombre)
        self.color = color

    def hablar(self):
        print("miau")

class Pato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre)
        self.color = color

    def hablar(self):
        print("cuak")

class Oveja(Animal):
    def __init__(self, nombre, tamaño):
        super().__init__(nombre)
        self.tamaño = tamaño

    def hablar(self):
        print("Mee")

class Vaca(Animal):
    def __init__(self, nombre, peso):   
        super().__init__(nombre)
        self.peso = peso
    
    def hablar(self):
        print("Muu")