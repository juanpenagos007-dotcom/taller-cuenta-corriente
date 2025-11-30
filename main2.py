from version2 import CuentaCorriente

if __name__ == "__main__":
    c1 = CuentaCorriente("Juan Pérez", 5000)
    c2 = CuentaCorriente("María Gómez", 2000)

    c1.set_ingreso(1000)
    c1.set_retiro(300)
    CuentaCorriente.transferencia(c1, c2, 500)

    print(c1.get_datos_cuenta())
    print(c2.get_datos_cuenta())
