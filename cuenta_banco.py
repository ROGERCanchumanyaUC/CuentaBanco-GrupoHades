class CuentaBanco:
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        """
        Constructor de la clase CuentaBanco.

        :param titular: Nombre del titular de la cuenta
        :param saldo_inicial: Saldo inicial de la cuenta (por defecto 0.0)
        """
        self.titular = titular
        self.saldo = saldo_inicial

    def deposito_cuenta(self, monto: float):
        """
        Deposita un monto en la cuenta.

        :param monto: Cantidad a depositar
        :raises TypeError: Si el monto no es numérico
        :raises ValueError: Si el monto no es positivo
        """
        if not isinstance(monto, (int, float)):
            raise TypeError("El monto debe ser un valor numérico")

        if monto <= 0:
            raise ValueError("El monto debe ser mayor a cero")

        self.saldo += monto
        print(f"Depósito exitoso. Nuevo saldo: ${self.saldo:.2f}")

    def retiro_cuenta(self, monto: float):
        """
        Retira un monto de la cuenta.

        :param monto: Cantidad a retirar
        :raises TypeError: Si el monto no es numérico
        :raises ValueError: Si el monto no es positivo o excede el saldo
        """
        if not isinstance(monto, (int, float)):
            raise TypeError("El monto debe ser un valor numérico")

        if monto <= 0:
            raise ValueError("El monto debe ser mayor a cero")

        if monto > self.saldo:
            raise ValueError(
                f"Saldo insuficiente. Saldo disponible: ${self.saldo:.2f}"
            )

        self.saldo -= monto
        print(f"Retiro exitoso. Nuevo saldo: ${self.saldo:.2f}")

    def transferencia_cuenta(self, monto: float, cuenta_destino):
        """
        Transfiere un monto a otra cuenta bancaria.

        :param monto: Cantidad a transferir
        :param cuenta_destino: Cuenta destino (objeto CuentaBanco)
        :raises TypeError: Si el monto no es numérico o cuenta_destino inválida
        :raises ValueError: Si el monto no es positivo o excede el saldo
        """
        if not isinstance(monto, (int, float)):
            raise TypeError("El monto debe ser un valor numérico")

        if not isinstance(cuenta_destino, CuentaBanco):
            raise TypeError(
                "La cuenta destino debe ser un objeto CuentaBanco válido"
            )

        if monto <= 0:
            raise ValueError("El monto debe ser mayor a cero")

        if monto > self.saldo:
            raise ValueError(
                f"Saldo insuficiente. Saldo disponible: ${self.saldo:.2f}"
            )

        self.saldo -= monto
        cuenta_destino.saldo += monto
        print(
            f"Transferencia exitosa de ${monto:.2f} "
            f"a {cuenta_destino.titular}"
        )
        print(f"Nuevo saldo: ${self.saldo:.2f}")

    def saldo_cuenta(self) -> float:
        """
        Retorna el saldo actual de la cuenta.

        :return: Saldo actual
        """
        return self.saldo
