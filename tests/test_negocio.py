import unittest
from excepciones import (
    DatoInvalidoError,
    ElementoNoEncontradoError,
    OperacionNoPermitidaError,
)
from gestor.gestor_facturacion import GestorFacturacion
from gestor.operaciones_caja import OperacionesCaja
from modelos.entidades import DetalleItem


class TestNegocioFacturacion(unittest.TestCase):
    def setUp(self) -> None:
        self.gestor = GestorFacturacion()
        self.gestor.reiniciar()
        self.caja = OperacionesCaja(self.gestor)

    def test_calculo_factura_mas_igv(self) -> None:
        self.gestor.registrar_cliente("20261234567", "Bodega Don Pepe S.A.C.")
        producto = self.gestor.registrar_producto("P001", "Arroz Costeño 5kg", 50.00)
        items = [DetalleItem(producto, 5)]

        factura = self.gestor.emitir_comprobante("2", "20261234567", items, "Efectivo")
        self.assertAlmostEqual(factura.subtotal, 250.00, places=2)
        self.assertAlmostEqual(factura.igv, 45.00, places=2)
        self.assertAlmostEqual(factura.total, 295.00, places=2)
        self.assertEqual(factura.serie_numero, "F001-0001")

    def test_calculo_boleta_igv_incluido(self) -> None:
        self.gestor.registrar_cliente("45678910", "Jose Rodriguez")
        producto = self.gestor.registrar_producto("P002", "Aceite Primor 1L", 59.00)
        items = [DetalleItem(producto, 2)]

        boleta = self.gestor.emitir_comprobante("1", "45678910", items, "Yape/Plin")

        self.assertAlmostEqual(boleta.total, 118.00, places=2)
        self.assertAlmostEqual(boleta.subtotal, 100.00, places=2)
        self.assertAlmostEqual(boleta.igv, 18.00, places=2)
        self.assertEqual(boleta.serie_numero, "B001-0001")

    def test_excepcion_ruc_invalido(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            self.gestor.registrar_cliente("2026ABC", "Empresa Fantasma S.A.C.")

    def test_buscar_comprobante_por_serie_y_numero(self) -> None:
        self.gestor.registrar_cliente("20261234567", "Bodega Don Pepe S.A.C.")
        producto = self.gestor.registrar_producto("P001", "Arroz Costeño 5kg", 50.00)
        self.gestor.emitir_comprobante(
            "2", "20261234567", [DetalleItem(producto, 1)], "Efectivo"
        )
        segundo = self.gestor.emitir_comprobante(
            "2", "20261234567", [DetalleItem(producto, 2)], "Efectivo"
        )

        self.assertIs(self.caja.buscar_comprobante("F001-0002"), segundo)
        with self.assertRaises(ElementoNoEncontradoError):
            self.caja.buscar_comprobante("F001-9999")

    def test_cierre_caja_despues_de_baja(self) -> None:
        self.gestor.registrar_cliente("20261234567", "Bodega Don Pepe S.A.C.")
        self.gestor.registrar_cliente("45678910", "Jose Rodriguez")
        producto1 = self.gestor.registrar_producto("P001", "Arroz Costeño 5kg", 50.00)
        producto2 = self.gestor.registrar_producto("P002", "Aceite Primor 1L", 59.00)
        producto3 = self.gestor.registrar_producto("P003", "Caja de Leche Gloria", 100.00)

        factura = self.gestor.emitir_comprobante(
            "2", "20261234567", [DetalleItem(producto1, 5)], "Efectivo"
        )
        self.gestor.emitir_comprobante(
            "1", "45678910", [DetalleItem(producto2, 2)], "Efectivo"
        )
        self.gestor.emitir_comprobante(
            "2", "20261234567", [DetalleItem(producto3, 5)], "Tarjeta"
        )

        self.caja.anular_comprobante(
            factura.serie_numero, "Error en digitación de cantidad o datos"
        )
        resumen = self.caja.calcular_cierre_caja()

        self.assertAlmostEqual(resumen["total_bruto"], 1003.00, places=2)
        self.assertAlmostEqual(resumen["total_bajas"], 295.00, places=2)
        self.assertAlmostEqual(resumen["saldo_neto"], 708.00, places=2)

        with self.assertRaises(OperacionNoPermitidaError):
            self.caja.anular_comprobante(
                factura.serie_numero, "Devolución total de mercadería"
            )

if __name__ == "__main__":
    unittest.main()