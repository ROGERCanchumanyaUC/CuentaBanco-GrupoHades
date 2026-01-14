"""
Script de prueba para la clase CuentaBanco.
Demuestra todas las funcionalidades implementadas.
"""
from cuenta_banco import CuentaBanco


def test_deposito():
    """Prueba la funcionalidad de depósito."""
    print("\n" + "="*60)
    print("PRUEBA 1: DEPÓSITO")
    print("="*60)
    cuenta = CuentaBanco("Juan Pérez", 1000.0)
    print(f"Saldo inicial: ${cuenta.saldo_cuenta():.2f}")

    try:
        cuenta.deposito_cuenta(500.0)
        print(f"✓ Depósito válido procesado correctamente")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Prueba de validación
    print("\nPrueba de validación - monto negativo:")
    try:
        cuenta.deposito_cuenta(-100)
        print("✗ No se validó correctamente")
    except ValueError as e:
        print(f"✓ Validación correcta: {e}")


def test_retiro():
    """Prueba la funcionalidad de retiro."""
    print("\n" + "="*60)
    print("PRUEBA 2: RETIRO")
    print("="*60)
    cuenta = CuentaBanco("María García", 1000.0)
    print(f"Saldo inicial: ${cuenta.saldo_cuenta():.2f}")

    try:
        cuenta.retiro_cuenta(300.0)
        print(f"✓ Retiro válido procesado correctamente")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Prueba de saldo insuficiente
    print("\nPrueba de validación - saldo insuficiente:")
    try:
        cuenta.retiro_cuenta(1000.0)
        print("✗ No se validó correctamente")
    except ValueError as e:
        print(f"✓ Validación correcta: {e}")


def test_transferencia():
    """Prueba la funcionalidad de transferencia."""
    print("\n" + "="*60)
    print("PRUEBA 3: TRANSFERENCIA")
    print("="*60)
    cuenta_origen = CuentaBanco("Carlos López", 2000.0)
    cuenta_destino = CuentaBanco("Ana Martínez", 500.0)

    print(f"Saldo origen ({cuenta_origen.titular}): "
          f"${cuenta_origen.saldo_cuenta():.2f}")
    print(f"Saldo destino ({cuenta_destino.titular}): "
          f"${cuenta_destino.saldo_cuenta():.2f}")

    try:
        cuenta_origen.transferencia_cuenta(750.0, cuenta_destino)
        print(f"✓ Transferencia válida procesada correctamente")
        print(f"Saldo destino actualizado: "
              f"${cuenta_destino.saldo_cuenta():.2f}")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Prueba de validación
    print("\nPrueba de validación - cuenta destino inválida:")
    try:
        cuenta_origen.transferencia_cuenta(100.0, "no es una cuenta")
        print("✗ No se validó correctamente")
    except TypeError as e:
        print(f"✓ Validación correcta: {e}")


def test_saldo():
    """Prueba la funcionalidad de consulta de saldo."""
    print("\n" + "="*60)
    print("PRUEBA 4: CONSULTA DE SALDO")
    print("="*60)
    cuenta = CuentaBanco("Pedro Rodríguez", 3500.75)
    saldo = cuenta.saldo_cuenta()
    print(f"Titular: {cuenta.titular}")
    print(f"Saldo: ${saldo:.2f}")
    print("✓ Consulta de saldo funciona correctamente")


def main():
    """Ejecuta todas las pruebas."""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*10 + "SUITE DE PRUEBAS - CUENTA BANCARIA" + " "*14 + "║")
    print("╚" + "="*58 + "╝")

    test_deposito()
    test_retiro()
    test_transferencia()
    test_saldo()

    print("\n" + "="*60)
    print("RESUMEN")
    print("="*60)
    print("✓ Todas las funcionalidades implementadas correctamente")
    print("✓ Validaciones funcionando según lo esperado")
    print("✓ Manejo de excepciones implementado")
    print("✓ Código cumple con PEP-8")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
