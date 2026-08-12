from Modelos import Cliente
from validaciones import leer_texto, leer_monto
from datetime import datetime


def buscar_cliente(clientes, numero_cuenta):

    for cliente in clientes:

        if cliente.numero_cuenta == numero_cuenta:
            return cliente

    return None


def crear_cliente(clientes):

    print("\n" + "=" * 45)
    print("           CREACIÓN DE CUENTA")
    print("=" * 45)

    nombre = leer_texto("Ingresa tu nombre: ")
    apellido = leer_texto("Ingresa tu apellido: ")
    numero_cuenta = leer_texto(
        "Ingresa tu número de cuenta: "
    )

    if buscar_cliente(clientes, numero_cuenta):

        print("\n❌ Ese número de cuenta ya existe.")
        return

    nuevo_cliente = Cliente(
        nombre,
        apellido,
        numero_cuenta
    )

    clientes.append(nuevo_cliente)

    print("\n✅ Cuenta creada correctamente.")


def transferir(clientes):

    print("\n" + "=" * 45)
    print("              TRANSFERENCIA")
    print("=" * 45)

    cuenta_origen = leer_texto(
        "Número de cuenta de origen: "
    )

    origen = buscar_cliente(
        clientes,
        cuenta_origen
    )

    if origen is None:

        print("\n❌ La cuenta de origen no existe.")
        return

    cuenta_destino = leer_texto(
        "Número de cuenta de destino: "
    )

    destino = buscar_cliente(
        clientes,
        cuenta_destino
    )

    if destino is None:

        print("\n❌ La cuenta de destino no existe.")
        return

    if origen.numero_cuenta == destino.numero_cuenta:

        print(
            "\n❌ No puedes transferir dinero "
            "a la misma cuenta."
        )

        return

    monto = leer_monto(
        "Cantidad a transferir: $"
    )

    if monto > origen.balance:

        print("\n❌ Fondos insuficientes.")
        return

    origen.balance -= monto

    destino.recibir_transferencia(
        monto,
        origen.numero_cuenta
    )

    fecha = datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    )

    origen.historial.append({
        "fecha": fecha,
        "tipo": "TRANSFERENCIA ENVIADA",
        "monto": monto,
        "balance": origen.balance,
        "cuenta": destino.numero_cuenta
    })

    print(
        "\n✅ Transferencia realizada correctamente."
    )

    print(
        f"\n💸 ${monto:,.2f} enviados desde "
        f"{origen.numero_cuenta}"
    )

    print(
        f"💰 ${monto:,.2f} recibidos en "
        f"{destino.numero_cuenta}"
    )


def mostrar_cuentas(clientes):

    if not clientes:

        print(
            "\n📋 No existen cuentas registradas."
        )

        return

    print("\n" + "=" * 65)
    print("                       CUENTAS")
    print("=" * 65)

    for cliente in clientes:

        print(
            f"Cuenta: {cliente.numero_cuenta} | "
            f"Cliente: {cliente.nombre} "
            f"{cliente.apellido} | "
            f"Saldo: ${cliente.balance:,.2f}"
        )

    print("=" * 65)