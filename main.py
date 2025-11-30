from tallercuentacorriente import cuentacorriente

if __name__ == "__main__":
    # Crear dos cuentas
    c1 = cuentacorriente("Juan Pérez", 3000)
    c2 = cuentacorriente("María Gómez", 1500)

    # Mostrar saldos iniciales
    print(c1.get_saldo())
    print(c2.get_saldo())

    # Ingresar dinero a la primera cuenta
    c1.set_ingreso(500)
    print(c1.get_saldo())

    # Retirar dinero de la segunda cuenta
    c2.set_retiro(300)
    print(c2.get_saldo())

    # Mostrar datos completos de ambas cuentas
    print(c1.get_datos_cuenta())
    print(c2.get_datos_cuenta())
