from excepciones import DatoInvalidoError
from modelos.comprobante import Comprobante


class Boleta(Comprobante):
    FACTOR_IGV = 1.18

    def validar_documento_cliente(self) -> None:
        documento = str(self.cliente.documento).strip()
        if not (documento.isdigit() and len(documento) == 8):
            raise DatoInvalidoError(
                f"El DNI debe tener 8 dígitos numéricos. Recibido: '{documento}'"
            )

    def calcular_totales(self) -> tuple[float, float, float]:
        total = round(sum(item.calcular_importe() for item in self.items), 2)
        subtotal = round(total / self.FACTOR_IGV, 2)
        igv = round(total - subtotal, 2)
        return subtotal, igv, total

    def tipo_comprobante(self) -> str:
        return "Boleta"
