import unittest
from excepciones import DatoInvalidoError, OperacionNoPermitidaError
from gestor.gestor_facturacion import GestorFacturacion
from gestor.operaciones_caja import OperacionesCaja
from modelos.entidades import DetalleItem


class TestNegocioFacturacion(unittest.TestCase):
    def setUp(self) -> None:
        self.gestor = GestorFacturacion()
        self.gestor.reiniciar()
        self.caja = OperacionesCaja(self.gestor)

    def test_calculo_factura_mas_igv(self) -> None:
        #(Caro): Registrar cliente RUC y producto S/ 50.00, emitir Factura x 5 uds
        # y verificar con assertEqual: subtotal=250.00, igv=45.00, total=295.00.
        pass

    def test_calculo_boleta_igv_incluido(self) -> None:
        # (Caro): Registrar cliente DNI y producto S/ 59.00, emitir Boleta x 2 uds
        # y verificar: total=118.00, subtotal=100.00, igv=18.00.
        pass

    def test_excepcion_ruc_invalido(self) -> None:
        # (Caro): Usar assertRaises(DatoInvalidoError) al ingresar "2060ABC".
        pass

    def test_cierre_caja_despues_de_baja(self) -> None:
        # (Caro): Emitir comprobantes por 295, 118 y 590 (total 1003),
        # dar de baja el de 295 y verificar saldo_neto == 708.00.
        pass


if __name__ == "__main__":
    unittest.main()
