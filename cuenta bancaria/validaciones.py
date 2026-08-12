def leer_texto(mensaje):

    while True:
        texto = input(mensaje).strip()

        if not texto:
            print("⚠️ Este campo no puede estar vacío.")
            continue

        return texto


def leer_monto(mensaje):

    while True:
        texto = input(mensaje).strip()

        texto = texto.strip("'\"")
        texto = texto.replace(" ", "")
        texto = texto.replace(",", "")

        try:
            monto = float(texto)

            if monto <= 0:
                print("⚠️ El monto debe ser mayor que 0.")
                continue

            return monto

        except ValueError:
            print(
                "❌ Cantidad incorrecta."
                "\nIntroduce un monto válido."
                "\nEjemplo: 1500.50"
            )