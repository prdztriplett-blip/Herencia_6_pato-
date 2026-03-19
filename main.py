from clases.herencia2.cliente import Cliente
from clases.herencia2.empleado import Empleado


def main():
    cliente = Cliente("Juan","Perez","123","INE","VIP","C001")
    print(cliente)
    cliente.generarCodigo()


    empleado = Empleado("Ana","Lopez","456","INE","Tiempo completo",12000)
    print(empleado)
    empleado.calcularSueldo()


if __name__ == '__main__':
    main()
