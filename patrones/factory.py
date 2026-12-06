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

        # 1. Aqui, pasar el tipo de comprobante a mayusculas, para evitar posibles errores. (con OR)
        # 2. Abrir un condicion donde si tipo de comprobante es 1 o boleta se retorna a la clase Boleta
        # 3. Luego en la otra condicion si el tipo de comprobante es 2 o factura se retorna a la clase Factura
        # 4. Al ultimo si no es ninguna de las dos se lanza el error. (DATO INVALIDO)

        tipo_comprobante = tipo.strip().upper()

        if tipo_comprobante == "1" or tipo_comprobante == "BOLETA":
            return Boleta(serie_numero, cliente, items, metodo_pago)
        elif tipo_comprobante == "2" or tipo_comprobante == "FACTURA":
            return Factura(serie_numero, cliente, items, metodo_pago)
        else:
            raise DatoInvalidoError("El tipo de comprobante es INVALIDO.")