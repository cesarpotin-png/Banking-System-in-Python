from validaciones import leer_texto, leer_monto

from operaciones import (
    buscar_cliente,
    crear_cliente,
    transferir,
    mostrar_cuentas
)


def mostrar_menu():

    print("\n" + "=" * 50)
    print("                  BANCO PYTHON")
    print("=" * 50)

    print("1. 👤 Crear cuenta")
    print("2. 💰 Depositar dinero")
    print("3. 💸 Retirar dinero")
    print("4. 💳 Consultar saldo")
    print("5. 📋 Ver historial")
    print("6. 💱 Transferir dinero")
    print("7. 🏦 Ver todas las cuentas")
    print("8. 🚪 Salir")

    print("=" * 50)


def inicio():

    clientes = []

    print("\n🏦 Bienvenido a Banco Python")

    while True:

        mostrar_menu()

        opcion = input(
            "Selecciona una opción: "
        ).strip()

        # CREAR CUENTA

        if opcion == "1":

            crear_cliente(clientes)

        # DEPOSITAR

        elif opcion == "2":

            if not clientes:

                print(
                    "\n❌ No existen cuentas registradas."
                )

                continue

            numero_cuenta = leer_texto(
                "\nNúmero de cuenta: "
            )

            cliente = buscar_cliente(
                clientes,
                numero_cuenta
            )

            if cliente is None:

                print("\n❌ Cuenta no encontrada.")
                continue

            monto = leer_monto(
                "¿Cuánto deseas depositar?: $"
            )

            cliente.depositar(monto)

        # RETIRAR

        elif opcion == "3":

            if not clientes:

                print(
                    "\n❌ No existen cuentas registradas."
                )

                continue

            numero_cuenta = leer_texto(
                "\nNúmero de cuenta: "
            )

            cliente = buscar_cliente(
                clientes,
                numero_cuenta
            )

            if cliente is None:

                print("\n❌ Cuenta no encontrada.")
                continue

            monto = leer_monto(
                "¿Cuánto deseas retirar?: $"
            )

            cliente.retirar(monto)

        # CONSULTAR SALDO

        elif opcion == "4":

            numero_cuenta = leer_texto(
                "\nNúmero de cuenta: "
            )

            cliente = buscar_cliente(
                clientes,
                numero_cuenta
            )

            if cliente is None:

                print("\n❌ Cuenta no encontrada.")
                continue

            print(
                f"\n💳 Saldo disponible: "
                f"${cliente.balance:,.2f}"
            )

        # HISTORIAL

        elif opcion == "5":

            numero_cuenta = leer_texto(
                "\nNúmero de cuenta: "
            )

            cliente = buscar_cliente(
                clientes,
                numero_cuenta
            )

            if cliente is None:

                print("\n❌ Cuenta no encontrada.")
                continue

            cliente.mostrar_historial()

        # TRANSFERENCIA

        elif opcion == "6":

            if len(clientes) < 2:

                print(
                    "\n❌ Necesitas al menos dos cuentas "
                    "para realizar una transferencia."
                )

                continue

            transferir(clientes)

        # MOSTRAR CUENTAS

        elif opcion == "7":

            mostrar_cuentas(clientes)

        # SALIR

        elif opcion == "8":

            print(
                "\n👋 Gracias por utilizar Banco Python."
            )

            print("Hasta pronto.")

            break

        # OPCIÓN INVÁLIDA

        else:

            print(
                "\n⚠️ Opción inválida."
                "\nSelecciona una opción del 1 al 8."
            )


if __name__ == "__main__":
    inicio()