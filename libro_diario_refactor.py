class LibroDiario:
    """
    Clase que representa un libro diario contable.
    Permite registrar transacciones de ingreso y egreso
    y obtener un resumen general.
    """

    def __init__(self):
        """
        Inicializa el libro diario con una lista vacía de transacciones.
        """
        self.transacciones = []

    def agregar_transaccion(self, fecha: str, descripcion: str, monto: float, tipo: str):
        """
        Agrega una transacción al libro diario.

        :param fecha: Fecha de la transacción
        :param descripcion: Descripción de la transacción
        :param monto: Monto de la transacción (debe ser positivo)
        :param tipo: Tipo de transacción ('ingreso' o 'egreso')
        :raises ValueError: Si el monto es negativo o el tipo no es válido
        """

        if monto <= 0:
            raise ValueError("El monto debe ser un número positivo")

        if tipo not in ("ingreso", "egreso"):
            raise ValueError("El tipo de transacción debe ser 'ingreso' o 'egreso'")

        self.transacciones.append({
            "fecha": fecha,
            "descripcion": descripcion,
            "monto": monto,
            "tipo": tipo
        })

    def obtener_resumen(self) -> str:
        """
        Calcula el total de ingresos y egresos registrados.

        :return: Cadena con el resumen de ingresos y egresos
        """
        total_ingresos = 0
        total_egresos = 0

        for transaccion in self.transacciones:
            if transaccion["tipo"] == "ingreso":
                total_ingresos += transaccion["monto"]
            else:
                total_egresos += transaccion["monto"]

        return (
            f"Total ingresos: {total_ingresos} | "
            f"Total egresos: {total_egresos}"
        )
