from datetime import datetime


class Persona:

    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido


class Cliente(Persona):

    def __init__(self, nombre, apellido, numero_cuenta, balance=0.0):
        super().__init__(nombre, apellido)

        self.numero_cuenta = numero_cuenta
        self.balance = float(balance)
        self.historial = []

    def __str__(self):
        return (
            f"\nCliente: {self.nombre} {self.apellido}\n"
            f"Número de cuenta: {self.numero_cuenta}\n"
            f"Balance: ${self.balance:,.2f}"
        )

    def depositar(self, monto):
        self.balance += monto

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        self.historial.append({
            "fecha": fecha,
            "tipo": "DEPÓSITO",
            "monto": monto,
            "balance": self.balance
        })

        print(
            f"\n💰 Has depositado ${monto:,.2f}."
            f"\n💳 Nuevo balance: ${self.balance:,.2f}"
        )

    def retirar(self, monto):

        if monto > self.balance:
            print("\n❌ Fondos insuficientes.")
            return False

        self.balance -= monto

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        self.historial.append({
            "fecha": fecha,
            "tipo": "RETIRO",
            "monto": monto,
            "balance": self.balance
        })

        print(
            f"\n💸 Has retirado ${monto:,.2f}."
            f"\n💳 Nuevo balance: ${self.balance:,.2f}"
        )

        return True

    def recibir_transferencia(self, monto, cuenta_origen):

        self.balance += monto

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        self.historial.append({
            "fecha": fecha,
            "tipo": "TRANSFERENCIA RECIBIDA",
            "monto": monto,
            "balance": self.balance,
            "cuenta": cuenta_origen
        })

    def mostrar_historial(self):

        if not self.historial:
            print("\n📋 No hay movimientos registrados.")
            return

        print("\n" + "=" * 80)
        print("                    HISTORIAL DE MOVIMIENTOS")
        print("=" * 80)

        for movimiento in self.historial:

            signo = "+"

            if movimiento["tipo"] in [
                "RETIRO",
                "TRANSFERENCIA ENVIADA"
            ]:
                signo = "-"

            print(
                f"{movimiento['fecha']} | "
                f"{movimiento['tipo']:<25} | "
                f"{signo}${movimiento['monto']:,.2f} | "
                f"Saldo: ${movimiento['balance']:,.2f}"
            )

        print("=" * 80)