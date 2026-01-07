import Pyro4

def main():
    ns = Pyro4.locateNS()
    uri = ns.lookup("CalculadoraRemota")
    calc = Pyro4.Proxy(uri)

    while True:
        print("\n=== MENÚ DE CALCULADORA REMOTA ===")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Potencia")
        print("6. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "6":
            print("Saliendo del cliente...")
            break

        if opcion not in {"1", "2", "3", "4", "5"}:
            print("Opción no valida.. intente nuevamente")
            continue

        try:
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
        except ValueError:
            print(" Error debe ingresar números válidos")
            continue

        if opcion == "1":
            res = calc.sumar(a, b)
        elif opcion == "2":
            res = calc.restar(a, b)
        elif opcion == "3":
            res = calc.multiplicar(a, b)
        elif opcion == "4":
            res = calc.dividir(a, b)
        elif opcion == "5":
            res = calc.potencia(a, b)

        print(f"Resultado: {res}")

if __name__ == "__main__":
    main()
