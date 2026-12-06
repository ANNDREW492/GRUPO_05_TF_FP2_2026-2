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
        if not items:
            raise OperacionNoPermitidaError("No se puede emitir un comprobante sin ítems.")
        self.serie_numero = serie_numero
        self.cliente = cliente
        self.items = items
        self.metodo_pago = metodo_pago
        self.estado = "ACTIVO"
        self.motivo_baja = None
        self.validar_documento_cliente()
        self.subtotal, self.igv, self.total = self.calcular_totales()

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
        if self.estado == "DE BAJA":
            raise OperacionNoPermitidaError("El comprobante ya se encuentra dado de baja.")
        if not isinstance(motivo, str) or not motivo.strip():
            raise DatoInvalidoError("Debe indicar el motivo de la baja.")
        self.estado = "DE BAJA"
        self.motivo_baja = motivo.strip()

    def generar_resumen(self) -> str:
        lineas = [
            f"{self.tipo_comprobante().upper()} ELECTRÓNICA {self.serie_numero}",
            f"Cliente    : {self.cliente.nombre} ({self.cliente.documento})",
            f"Pago       : {self.metodo_pago}",
            f"Subtotal   : S/ {self.subtotal:,.2f}",
            f"IGV (18%)  : S/ {self.igv:,.2f}",
            f"TOTAL      : S/ {self.total:,.2f}",
            f"Estado     : {self.estado}",
        ]
        if self.motivo_baja:
            lineas.append(f"Motivo baja: {self.motivo_baja}")
        return "\n".join(lineas)

