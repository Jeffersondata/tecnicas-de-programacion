# Codigos que contiene las clases para gestionar diferente tipos de vehiculos.
class Vehiculo("ABC"):
    #Clase abstracta que representa un vehiculo.

    def __init__(self, marca, modelo, año, kilometraje):
        self._marca = marca  
        self._modelo = modelo
        self._año = año
        self._kilometraje = kilometraje
        #Propiedades para acceder a los atributos encapsulados
    def mostrar_info(self):
        return f"{self._marca} {self._modelo} ({self._año}) años"
  