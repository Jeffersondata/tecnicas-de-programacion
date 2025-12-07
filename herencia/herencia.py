#Clase que representa un automovil.
class Automovil(vehiculo):
    def __init__(self, marca, modelo, año, kilometraje, cilindrada ):
        # Inicializa los objeto del automovil
        super().__init__(marca, modelo, año,kilometraje)
        self.cilindrada = cilindrada
        # Descripcion del automovil 
def mostrar_info(self):
        return (f"automovil: {self._marca} {self._modelo} ({self._año}), "
                f"{self._kilometraje} años -cilindrada: {self.cilindrada}")
            