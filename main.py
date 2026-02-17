import random
import time
class Bala:
    
    def __init__(self, tipo):
        self.tipo = tipo
        self.defectuosa = random.choices([True, False], weights=[0.1, 0.9])[0]

class Cargador:

    def __init__(self, capacidad):
        self.municion = []
        self.max = capacidad
        self.atascado = False

    def is_empty(self):
        return len(self.municion) == 0 
        
    def esta_lleno(self):
        return len(self.municion) >= self.max
    
    def cargar(self, bala):
        if not self.esta_lleno():
              self.municion.append(bala)
              print(f"Bala de tipo {bala.tipo} cargada")
        else:
            print("El cargador esta completamente lleno")

    def disparar(self):
        if self.atascado:
            print("El arma esta atascada, limpia primero la recamara")
            return

        if self.is_empty():
            print("🚫 El cargador esta vacio, recargalo primero")

        else:
            bala_s = self.municion.pop()
            
            if bala_s.defectuosa == True:
                self.atascado = True
                print("La bala fallo !EL ARMA SE ATASCO¡")

            else:
                print("Se disparo con exito")

        
    def desatascar(self):
        if self.atascado:
            print("Limpiando la recamara")
            time.sleep(5)
            self.atascado = False
            print("Bala defectuosa removida, puedes continuar disparando")
            
        else:
            print("El arma no se encuentra atascada")


    





    
