from excepciones import DatoInvalidoError
from modelos.boleta import Boleta
from modelos.comprobante import Comprobante
from modelos.entidades import Cliente, DetalleItem
from modelos.factura import Factura


class ComprobanteFactory:
    @staticmethod
    def crear_comprobante(
        tipo: str,
        serie_numero: str,
        cliente: Cliente,
        items: list[DetalleItem],
        metodo_pago: str,
    ) -> Comprobante:
        # (Jaira): Patrón Factory Method.
        # Si tipo es "1" o "BOLETA" -> retornar Boleta(serie_numero, cliente, items, metodo_pago)
        # Si tipo es "2" o "FACTURA" -> retornar Factura(serie_numero, cliente, items, metodo_pago)
        # En otro caso -> lanzar DatoInvalidoError("Tipo de comprobante inválido.")
        raise NotImplementedError("Jaira: implementar crear_comprobante en ComprobanteFactory")
