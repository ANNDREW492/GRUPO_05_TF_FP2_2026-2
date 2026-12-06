from excepciones import DatoInvalidoError
from modelos.comprobante import Comprobante


class Factura(Comprobante):
    TASA_IGV = 0.18

    def validar_documento_cliente(self) -> None:
        documento = str(self.cliente.documento).strip()
        if not (documento.isdigit() and len(documento) == 11):
            raise DatoInvalidoError(
                f"El RUC debe tener 11 dígitos numéricos. Recibido: '{documento}'"
            )


    def calcular_totales(self) -> tuple[float, float, float]:
        subtotal = round(sum(item.calcular_importe() for item in self.items), 2)
        igv = round(subtotal * self.TASA_IGV, 2)
        total = round(subtotal + igv, 2)
        return subtotal, igv, total
    
    def tipo_comprobante(self) -> str:
        return "Factura"
