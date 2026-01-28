"""
Archivo: libro_diario_refactor.py
Descripción:
Versión refactorizada del sistema de libro diario contable.

Modificaciones realizadas:
- Se corrigió la indentación y el estilo del código según la convención PEP8.
- Se renombraron clases, métodos y variables para mejorar la claridad y legibilidad.
- Se agregaron docstrings para documentar la finalidad de las clases y métodos.
- Se implementó validación de datos de entrada (tipo de transacción y monto positivo).
- Se separó la lógica de cálculo de la lógica de presentación.
- Se incorporaron anotaciones de tipo (type hints).
- Se utilizaron constantes para evitar literales mágicos.

Autor: Rodnny Moreno
Carrera: Negocios Digitales
Materia: Calidad de Software
Fecha: 2026-01-28
"""

from typing import List, Dict

TIPOS_TRANSACCION = ("ingreso", "egreso")


class LibroDiario:
    """
    Clase que representa un libro diario contable.
    Permite registrar transacciones y calcular ingresos y egresos.
    """

    def __init__(self) -> None:
        """
        Inicializa el libro diario con una lista vacía de transacciones.
        """
        self.transacciones: List[Dict[str, str | float]] = []

    def agregar_transaccion(
        self,
        fecha: str,
        descripcion: str,
        monto: float,
        tipo: str
    ) -> None:
        """
        Agrega una transacción validada al libro diario.

        :param fecha: Fecha de la transacción
        :param descripcion: Descripción de la transacción
        :param monto: Monto positivo
        :param tipo: 'ingreso' o 'egreso'
        :raises ValueError: Si los datos no son válidos
        """

        if monto <= 0:
            raise ValueError("El monto debe ser un número positivo")

        if tipo not in TIPOS_TRANSACCION:
            raise ValueError(
                "El tipo de transacción debe ser 'ingreso' o 'egreso'"
            )

        transaccion: Dict[str, str | float] = {
            "fecha": fecha,
            "descripcion": descripcion,
            "monto": monto,
            "tipo": tipo
        }

        self.transacciones.append(transaccion)

    def calcular_resumen(self) -> Dict[str, float]:
        """
        Calcula los totales de ingresos y egresos.

        :return: Diccionario con los totales calculados
        """
        total_ingresos: float = 0.0
        total_egresos: float = 0.0

        for transaccion in self.transacciones:
            if transaccion["tipo"] == "ingreso":
                total_ingresos += float(transaccion["monto"])
            else:
                total_egresos += float(transaccion["monto"])

        return {
            "ingresos": total_ingresos,
            "egresos": total_egresos
        }

    def mostrar_resumen(self) -> str:
        """
        Genera una representación en texto del resumen contable.

        :return: Cadena formateada con los totales
        """
        resumen = self.calcular_resumen()

        return (
            f"Total ingresos: {resumen['ingresos']} | "
            f"Total egresos: {resumen['egresos']}"
        )
