def sumar(x, y):
    return x + y

def restar(x, y):
    return x - y

def multiplicar(x, y):
    return x * y

def dividir(x, y):
    if y == 0:
        raise ValueError("No se puede dividir por cero.")
    return x / y

def main():
    print("--- Calculadora Básica ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    while True:
        opcion = input("\nSelecciona una operación (1/2/3/4) o 'q' para salir: ")

        if opcion.lower() == 'q':
            print("Saliendo de la calculadora...")
            break

        if opcion in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))

                if opcion == '1':
                    print(f"Resultado: {num1} + {num2} = {sumar(num1, num2)}")
                elif opcion == '2':
                    print(f"Resultado: {num1} - {num2} = {restar(num1, num2)}")
                elif opcion == '3':
                    print(f"Resultado: {num1} * {num2} = {multiplicar(num1, num2)}")
                elif opcion == '4':
                    try:
                        print(f"Resultado: {num1} / {num2} = {dividir(num1, num2)}")
                    except ValueError as e:
                        print(f"Error: {e}")

            except ValueError:
                print("Error: Entrada inválida. Por favor ingresa números válidos.")
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()