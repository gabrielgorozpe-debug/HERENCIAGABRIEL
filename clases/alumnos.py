# referencia de clase
from clases.personas import Persona

class Alumno(Persona):
    def __init__(self):
        super().__init__()
        self.cuenta = ""
        
    def leerDatosAlumnos(self):
        self.cuenta = input("Cuenta. ")

    def mostrarDatosAlumnos(self):
        print(self.cuenta)