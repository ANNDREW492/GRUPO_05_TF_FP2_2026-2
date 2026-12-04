from excepciones import DatoInvalidoError, ElementoNoEncontradoError
from modelos.comprobante import Comprobante
from modelos.entidades import Cliente, DetalleItem, Producto
from patrones.factory import ComprobanteFactory


class GestorFacturacion:
    _instancia = None

    def __new__(cls):
        # Patrón Singleton: garantiza una única instancia del gestor en todo el sistema.
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._inicializar()
        return cls._instancia

    def _inicializar(self) -> None:
        self.clientes: dict[str, Cliente] = {}
        self.productos: dict[str, Producto] = {}
        self.comprobantes: list[Comprobante] = []
        self._corr_boleta: int = 0
        self._corr_factura: int = 0

    def reiniciar(self) -> None:
        """Limpia el estado del Singleton (útil para pruebas unitarias)."""
        self._inicializar()

    def registrar_cliente(self, documento: str, nombre: str) -> Cliente:
        # (Jaira): Crear Cliente(documento, nombre), guardarlo en
        # self.clientes[documento] y retornarlo.
        raise NotImplementedError("Jaira: implementar registrar_cliente")

    def registrar_producto(self, codigo: str, nombre: str, precio: float) -> Producto:
        # (Jaira): Crear Producto(codigo, nombre, precio), guardarlo en
        # self.productos[codigo] y retornarlo.
        raise NotImplementedError("Jaira: implementar registrar_producto")

    def obtener_cliente(self, documento: str) -> Cliente:
        # (Jaira): Buscar en self.clientes por documento;
        # si no existe, lanzar ElementoNoEncontradoError.
        raise NotImplementedError("Jaira: implementar obtener_cliente")

    def obtener_producto(self, codigo: str) -> Producto:
        #(Jaira): Buscar en self.productos por codigo;
        # si no existe, lanzar ElementoNoEncontradoError.
        raise NotImplementedError("Jaira: implementar obtener_producto")

    def emitir_comprobante(
        self, tipo: str, documento_cliente: str, items: list[DetalleItem], metodo_pago: str
    ) -> Comprobante:
        # (Jaira): Obtener cliente con self.obtener_cliente(documento_cliente),
        # generar serie_numero correlativo (ej. B001-0001 para Boleta o F001-0001 para Factura),
        # instanciar usando ComprobanteFactory.crear_comprobante(...),
        # agregar a self.comprobantes y retornar el comprobante creado.
        raise NotImplementedError("Jaira: implementar emitir_comprobante")
