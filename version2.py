import random

class CuentaCorriente:
    def __init__(self, nombre_titular, saldo):
        if saldo < 0:
            print("Error: el saldo no puede ser negativo.")
            saldo = 0
        self.nombre_titular = nombre_titular
        self.saldo = saldo
        self.numero_cuenta = random.randint(1000000000, 9999999999)

    def set_ingreso(self, ingreso):
        try:
            if ingreso <= 0:
                raise ValueError("El ingreso debe ser mayor que cero.")
            self.saldo += ingreso
        except ValueError as e:
            print(e)

    def set_retiro(self, retiro):
        try:
            if retiro <= 0:
                raise ValueError("El retiro debe ser mayor que cero.")
            if retiro > self.saldo:
                raise ValueError("No hay suficiente saldo.")
            self.saldo -= retiro
        except ValueError as e:
            print(e)

    @staticmethod
    def transferencia(cuenta1, cuenta2, cantidad):
        try:
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser positiva.")
            if cantidad > cuenta1.saldo:
                raise ValueError("Saldo insuficiente para transferir.")
            cuenta1.saldo -= cantidad
            cuenta2.saldo += cantidad
        except ValueError as e:
            print(e)

    def get_saldo(self):
        return self.saldo

    def get_datos_cuenta(self):
        return f"Titular: {self.nombre_titular}, Nº cuenta: {self.numero_cuenta}, Saldo: {self.saldo}"
