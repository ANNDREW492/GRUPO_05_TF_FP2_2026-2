from excepciones import DatoInvalidoError
from modelos.comprobante import Comprobante


class Factura(Comprobante):
    TASA_IGV = 0.18

    def validar_documento_cliente(self) -> None:
        # (Jessica): Validar que self.cliente.documento tenga 11 dígitos numéricos (RUC).
        # Si no cumple, lanzar DatoInvalidoError.
        raise NotImplementedError("Jessica: implementar validar_documento_cliente en Factura")

    def calcular_totales(self) -> tuple[float, float, float]:
        # (Jessica): Polimorfismo B2B — los precios son base imponible (sin IGV).
        # subtotal = round(sum(item.calcular_importe() for item in self.items), 2)
        # igv = round(subtotal * self.TASA_IGV, 2)
        # total = round(subtotal + igv, 2)
        # Retornar (subtotal, igv, total)
        raise NotImplementedError("Jessica: implementar calcular_totales en Factura")

    def tipo_comprobante(self) -> str:
        return "Factura"
