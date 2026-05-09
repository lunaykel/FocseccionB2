class Perro:
 
    def __init__(self, nombre, raza):
        self.nombre = nombre 
        self.raza = raza     

    def ladrar(self):
        return f"{self.nombre} dice: ¡Guau!"
    
mi_perro = Perro("Rex", "Pastor Alemán")
tu_perro = Perro("Luna", "Poodle")

print(mi_perro.ladrar())  
print(tu_perro.raza)    