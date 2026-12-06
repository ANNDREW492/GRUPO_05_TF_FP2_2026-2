from excepciones import ElementoNoEncontradoError
from gestor.gestor_facturacion import GestorFacturacion
from modelos.comprobante import Comprobante

class OperacionesCaja:
    def __init__(self, gestor: GestorFacturacion) -> None:
        self.gestor = gestor


    def buscar_comprobante(sef, serie_numero: str) -> Comprobante:
        for comprobante in self.gestor.comprobantes:
            return comprobante
        

        raise ElementoNoEncontradoError (f"No existe el comprobante {serie_numero}")
    

    def buscar_por_cliente (self, documento: str) -> list [Comprobante]:
        lstEncontrados = []
        for comprobante in self.gestor.comprobantes:
            if comprobante.cliente.documento == documento:
                lstEncontrados.append(comprobante)

        if not lstEncontrados:
            raise ElementoNoEncontradoError(f"El cliente {documento} no tiene comprobante")
        return lstEncontrados
    

    def anular_comprobante (self, serie_numero: str, motivo: str) -> Comprobante:
        Comprobante = self.buscar_comprobante (serie_numero)
        Comprobante.dar_de_baja(motivo)

        return Comprobante
    

    def listar_comprobante (self) -> list[Comprobante]:
        return self.gestor.comprobantes
    

    def calcular_cierre_caja(self) -> dict[str, float]:

        total_bruto = 0
        total_bajas = 0

        for comprobante in self.gestor.comprobantes:
            total_bruto += comprobante.total
            if comprobante.estado == "De Baja":
                total_bajas += comprobante.total

        saldo_neto = total_bruto - total_bajas

        return { 

            "total_bruto": round(total_bruto,2),
            "total_bajas": round(total_bajas,2),
            "saldo_neto": round(saldo_neto,2),
        }
