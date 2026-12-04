from abc import ABC, abstractmethod
from excepciones import DatoInvalidoError, OperacionNoPermitidaError
from modelos.entidades import Cliente, DetalleItem


class Comprobante(ABC):
    def __init__(
        self,
        serie_numero: str,
        cliente: Cliente,
        items: list[DetalleItem],
        metodo_pago: str = "Efectivo",
    ) -> None:
        # (Matthew): Validar que items no esté vacío (lanzar OperacionNoPermitidaError).
        # Asignar self.serie_numero, self.cliente, self.items, self.metodo_pago,
        # self.estado = "ACTIVO" y self.motivo_baja = None.
        # Llamar a self.validar_documento_cliente() y luego a self.calcular_totales()
        # guardando self.subtotal, self.igv y self.total.
        raise NotImplementedError("Matthew: implementar __init__ de Comprobante")

    @abstractmethod
    def validar_documento_cliente(self) -> None:
        pass

    @abstractmethod
    def calcular_totales(self) -> tuple[float, float, float]:
        pass

    @abstractmethod
    def tipo_comprobante(self) -> str:
        pass

    def dar_de_baja(self, motivo: str) -> None:
        # (Matthew): Si self.estado == "DE BAJA", lanzar OperacionNoPermitidaError.
        # Si motivo está vacío, lanzar DatoInvalidoError.
        # Cambiar self.estado = "DE BAJA" y guardar self.motivo_baja = motivo.
        raise NotImplementedError("Matthew: implementar dar_de_baja")

    def generar_resumen(self) -> str:
        # (Matthew): Retornar el texto formateado del comprobante emitido
        # (tipo, serie_numero, cliente, metodo_pago, subtotal, igv, total y estado).
        raise NotImplementedError("Matthew: implementar generar_resumen")
