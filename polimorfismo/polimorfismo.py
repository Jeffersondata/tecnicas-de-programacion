
class Moto(herencia):
    def __init__(self, marca, modelo, año, kilometraje, propietario):
        super().__init__(marca, modelo, año, kilometraje)
        self.__propietario = propietario

    # Polimorfismo nuevamente aplicado
    def mostrar_info(self):
        return (f"moto: {self._marca} {self._modelo} ({self._año}), "
                f"{self._kilometraje} años - propietario : {self.__propietario}")
    
    #Ejemplo de uso

if __name__== "__main__":
        #Ejemplo de uso de las clases Vehiculo, automovil, moto
        vehiculos = [
        Automovil("mazda","bt 4x4", 2021, 356.000, 1.150),
        Moto("suzuki","gixxer", 2016, 32.000, javier)
    ]
     for vehiculo in vehiculo:
     print(vehiculo.descripcion())