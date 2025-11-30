import random
class cuentacorriente:
    def __init__(self,Nombre_titular:str,saldo:float):
        self.nombre_titular = Nombre_titular
        self.saldo = saldo
        self.numero_cuenta = abs(random.randint(0,10*9))
        
    def set_ingreso(self,ingreso:float):
        if ingreso<= 0:
            print("no se permiten ingresos negativos")
        else:
            self.saldo += ingreso 
            
    def set_retiro(self,retiro:float):
        if retiro > self.saldo:
            print("fondos insuficientes para el retiro")
        else:
            self.saldo-=retiro    
            
    def get_saldo(self)->str:
        return f"saldo disponible:{self.saldo}"
    
    @staticmethod
    def transferencia(titular1,titular2,cantidad:float):
        titular2 += cantidad
        titular1 -= cantidad
    
    def get_datos_cuenta(self)->str:
        return f"Titular: {self.nombre_titular}, Número de cuenta: {self.numero_cuenta}, Saldo: {self.saldo}"