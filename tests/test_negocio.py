import unittest
from excepciones import DatoInvalidoError, OperacionNoPermitidaError
from gestor.gestor_facturacion import GestorFacturacion
from gestor.operaciones_caja import OperacionesCaja
from modelos.entidades import DetalleItem

class TestNegocioFacturacion (unittest.TestCase):
    def setup(self) -> None:
        self.gestor = GestorFacturacion()
        self.gestor.reiniciar()
        self.caja = OperacionesCaja(self.gestor)


    def test_calculo_factura_mas_igv (self) -> None:
        self.gestor.registrar_cliente ("20261234567", "Bodega Don Pepe S.A.C.")
        objProducto = self.gestor.registrar_producto("P001", "Arroz Costeño 5kg", 50.00)
        lstItems = [DetalleItem(objProducto, 5)]

        objFactura = self.gestor.emitir_comprobante("2", "20261234567", lstItems, "Efectivo")
        self.assertAlmostEqual(objFactura.subtotal, 250.00, places=2)
        self.assertAlmostEqual(objFactura.igv, 45.00, places=2)
        self.assertAlmostEqual(objFactura.total, 295.00, places=2)


    def test_calculo_boleta_igv_inluido (self) -> None:
        self.gestor.registrar_cliente("45678910" "Jose Rodriguez")
        objProducto = self.gestor.registrar_producto ("P002", "Aceite Primor 1L", 59.00)
        lstItems = [DetalleItem(objProducto,2)]

        objBoleta = self.gestor.emitir_comprobante ("1", "45678910", lstItems, "Yape/Plin")

        self.assertAlmostEqual(objBoleta.total, 118.00, places=2)
        self.assertAlmostEqual(objBoleta.subtotal, 100.00, places=2)
        self.assertAlmostEqual(objBoleta.igv, 18.00, places=2)


def test_excepcion_ruc_invalido(self) -> None:
    with self.assertRaises (DatoInvalidoError):
        self.gestor.registrar_cliente ("2026ABC", "Empresa Fantasma S.A.C.")

def test_cierre_caja_despues_de_baja(self) -> None:
    self.gestor.registrar_cliente("20261234567", "Bodega Don Pepe S.A.C.")
    self.gestor.registrar_cliente("45678910", "Jose Rodriguez")
    objProducto1= self.gestor.registrar_producto("P001", "Arroz Costeño 5kg", 50.00)
    objProducto2= self.gestor.registrar_producto("P002", "Aceite Primor 1L", 59.00)
    objProducto3= self.gestor.registrar_producto("P003", "Caja de Leche Gloria", 100.00)


    objFactura1 = self.gestor.emitir_comprobante("2", "20261234567", [DetalleItem(objProducto1, 5)], "Efectivo")
    self.gestor.emitir_comprobante("1", "45678910", (DetalleItem(objProducto2, 2)), "Efectivo")
    self.gestor.emitir_comprobante("2", "20261234567", (DetalleItem(objProducto3, 5)), "Tarjeta")  

    self.caja.anular_comprobante(objFactura1.serie-numero, "Error en digitación decantidad o datos")
    resumen = self.caja.calcular_cierre_caja()

    self.assertAlmostEqual (resumen["total_bruto"], 1003.00, places=2)
    self.assertAlmostEqual (resumen["total_bajas"], 295.00, places=2)
    self.assertAlmostEqual (resumen["saldo_neto"], 708.00, places=2)

    with self.asertRaises(OperacionNoPermitidaError):
        self.caja.anular_comprobante(objFactura1.serie_numero, "Devolucion total de mercadería")

if __name__ == "__main__":
    unittest.main()