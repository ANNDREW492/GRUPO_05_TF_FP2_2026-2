from excepciones import ElementoNoEncontradoError
from gestor.gestor_facturacion import GestorFacturacion
from modelos.comprobante import Comprobante


class OperacionesCaja:
    def __init__(self, gestor: GestorFacturacion) -> None:
        self.gestor = gestor

    def buscar_comprobante(self, serie_numero: str) -> Comprobante:
        # (Caro): Recorrer self.gestor.comprobantes buscando por serie_numero.
        # Si no existe, lanzar ElementoNoEncontradoError.
        raise NotImplementedError("Caro: implementar buscar_comprobante")

    def anular_comprobante(self, serie_numero: str, motivo: str) -> Comprobante:
        # (Caro): Usar self.buscar_comprobante(serie_numero),
        # llamar a comprobante.dar_de_baja(motivo) y retornar el comprobante.
        raise NotImplementedError("Caro: implementar anular_comprobante")

    def listar_comprobantes(self) -> list[Comprobante]:
        # (Caro): Retornar la lista self.gestor.comprobantes.
        raise NotImplementedError("Caro: implementar listar_comprobantes")

    def calcular_cierre_caja(self) -> dict[str, float]:
        # (Caro): Calcular sobre self.gestor.comprobantes:
        # total_bruto = suma de c.total de todos los comprobantes
        # total_bajas = suma de c.total donde c.estado == "DE BAJA"
        # saldo_neto = total_bruto - total_bajas
        # Retornar {"total_bruto": ..., "total_bajas": ..., "saldo_neto": ...}
        raise NotImplementedError("Caro: implementar calcular_cierre_caja")
