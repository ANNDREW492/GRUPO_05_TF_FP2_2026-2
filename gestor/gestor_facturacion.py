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
        cliente = Cliente(documento, nombre)
        self.clientes[cliente.documento] = cliente
        return cliente

    def registrar_producto(self, codigo: str, nombre: str, precio: float) -> Producto:
        producto = Producto(codigo, nombre, precio)
        self.productos[producto.codigo] = producto
        return producto

    def obtener_cliente(self, documento: str) -> Cliente:
        try:
            return self.clientes[documento]
        except KeyError as error:
            raise ElementoNoEncontradoError(
                f"No existe el cliente con documento {documento}."
            ) from error

    def obtener_producto(self, codigo: str) -> Producto:
        try:
            return self.productos[codigo]
        except KeyError as error:
            raise ElementoNoEncontradoError(
                f"No existe el producto con código {codigo}."
            ) from error

    def emitir_comprobante(
        self, tipo: str, documento_cliente: str, items: list[DetalleItem], metodo_pago: str
    ) -> Comprobante:
        if not isinstance(tipo, str):
            raise DatoInvalidoError("El tipo de comprobante es INVALIDO.")

        tipo_normalizado = tipo.strip().upper()
        if tipo_normalizado in ("1", "BOLETA"):
            siguiente_correlativo = self._corr_boleta + 1
            serie_numero = f"B001-{siguiente_correlativo:04d}"
            es_boleta = True
        elif tipo_normalizado in ("2", "FACTURA"):
            siguiente_correlativo = self._corr_factura + 1
            serie_numero = f"F001-{siguiente_correlativo:04d}"
            es_boleta = False
        else:
            raise DatoInvalidoError("El tipo de comprobante es INVALIDO.")

        cliente = self.obtener_cliente(documento_cliente)
        comprobante = ComprobanteFactory.crear_comprobante(
            tipo_normalizado, serie_numero, cliente, items, metodo_pago
        )
        if es_boleta:
            self._corr_boleta = siguiente_correlativo
        else:
            self._corr_factura = siguiente_correlativo
        self.comprobantes.append(comprobante)
        return comprobante
