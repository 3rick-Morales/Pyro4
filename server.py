import Pyro4

@Pyro4.expose
class Calculadora:

    def sumar(self, a, b):
        return a + b

    def restar(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            return "Error división por cero"
        return a / b

    def potencia(self, a, b):
        return a ** b


def main():
    calc = Calculadora()
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(calc)
    ns.register("CalculadoraRemota", uri)

    print("Objeto remoto registrado exitosamente")
    print("Esperando conexiones de clientes...")
    daemon.requestLoop()


if __name__ == "__main__":
    main()
