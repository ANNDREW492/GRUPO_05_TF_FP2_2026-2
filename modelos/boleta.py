from excepciones import DatoInvalidoError
from modelos.comprobante import Comprobante


class Boleta(Comprobante):
    FACTOR_IGV = 1.18

    def validar_documento_cliente(self) -> None:
        #(Jessica): Validar que self.cliente.documento tenga 8 dígitos numéricos (DNI).
        # Si no cumple, lanzar DatoInvalidoError.
        raise NotImplementedError("Jessica: implementar validar_documento_cliente en Boleta")

    def calcular_totales(self) -> tuple[float, float, float]:
        # (Jessica): Polimorfismo minorista — los precios ya incluyen IGV.
        # total = round(sum(item.calcular_importe() for item in self.items), 2)
        # subtotal = round(total / self.FACTOR_IGV, 2)
        # igv = round(total - subtotal, 2)
        # Retornar (subtotal, igv, total)
        raise NotImplementedError("Jessica: implementar calcular_totales en Boleta")

    def tipo_comprobante(self) -> str:
        return "Boleta"
