from cuenta_banco import CuentaBanco


def mostrar_menu():
    """Muestra el menú de opciones."""
    print("\n" + "="*50)
    print("         SISTEMA DE CUENTA BANCARIA")
    print("="*50)
    print("1. Depósito")
    print("2. Retiro")
    print("3. Transferencia")
    print("4. Consulta de saldo")
    print("5. Salir")
    print("="*50)


def realizar_deposito(cuenta):
    """Realiza un depósito en la cuenta."""
    try:
        monto = float(input("Ingrese el monto a depositar: $"))
        cuenta.deposito_cuenta(monto)
    except ValueError as e:
        print(f"Error: {e}")
    except TypeError as e:
        print(f"Error: {e}")


def realizar_retiro(cuenta):
    """Realiza un retiro de la cuenta."""
    try:
        monto = float(input("Ingrese el monto a retirar: $"))
        cuenta.retiro_cuenta(monto)
    except ValueError as e:
        print(f"Error: {e}")
    except TypeError as e:
        print(f"Error: {e}")


def realizar_transferencia(cuenta_origen, cuenta_destino):
    """Realiza una transferencia entre cuentas."""
    try:
        monto = float(input("Ingrese el monto a transferir: $"))
        cuenta_origen.transferencia_cuenta(monto, cuenta_destino)
    except ValueError as e:
        print(f"Error: {e}")
    except TypeError as e:
        print(f"Error: {e}")


def consultar_saldo(cuenta):
    """Consulta y muestra el saldo de la cuenta."""
    saldo = cuenta.saldo_cuenta()
    print(f"\nTitular: {cuenta.titular}")
    print(f"Saldo actual: ${saldo:.2f}")


def main():
    """Función principal del programa."""
    # Crear cuentas de prueba
    cuenta_origen = CuentaBanco("Titular Principal", 1000.0)
    cuenta_destino = CuentaBanco("Cuenta Destino", 500.0)

    print("\n¡Bienvenido al Sistema Bancario!")
    print(f"Cuenta activa: {cuenta_origen.titular}")

    while True:
        mostrar_menu()

        try:
            opcion = input("\nSeleccione una opción (1-5): ").strip()

            if opcion == "1":
                realizar_deposito(cuenta_origen)
            elif opcion == "2":
                realizar_retiro(cuenta_origen)
            elif opcion == "3":
                realizar_transferencia(cuenta_origen, cuenta_destino)
            elif opcion == "4":
                consultar_saldo(cuenta_origen)
            elif opcion == "5":
                print("\n¡Gracias por usar nuestro sistema bancario!")
                print("¡Hasta pronto!")
                break
            else:
                print("\nOpción inválida. Por favor seleccione una opción "
                      "del 1 al 5.")
        except KeyboardInterrupt:
            print("\n\nOperación cancelada por el usuario.")
            print("¡Hasta pronto!")
            break
        except Exception as e:
            print(f"\nError inesperado: {e}")


if __name__ == "__main__":
    main()
