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

        # 1. Crear una condicion de si el cliente ya existe en los registros
        # 2. Si no existe, crear un nuevo cliente, con su DOCUMENTO y NOMBRE
        # 3. Guardar al cliente en el diccionario clientes ya creado con su documento.
        # 4. Y retornar con el nuevo cliente.

        if documento in self.clientes:
            raise DatoInvalidoError(f"El cliente con el documento {documento} YA EXISTE.")

        nuevo_cliente = Cliente(documento, nombre)
        self.clientes[documento] = nuevo_cliente
        return nuevo_cliente

    def registrar_producto(self, codigo: str, nombre: str, precio: float) -> Producto:

        # 1. Crear una condicion de si el producto existe con anterioridad
        # 2. Si no existe crear un nuevo producto con su CODIGO, NOMBRE y PRECIO.
        # 3. El nuevo producto se guarda en el diccionario de productos por medio de su codigo.
        # 4. Por ultimo retornar el nuevo producto.

        if codigo in self.productos:
            raise DatoInvalidoError(f"El producto con el codigo {codigo} YA EXISTE.")

        nuevo_producto = Producto(codigo, nombre, precio)
        self.productos[codigo] = nuevo_producto
        return nuevo_producto

    def obtener_cliente(self, documento: str) -> Cliente:

        # 1. Buscar al cliente en el DICCIONARIO de clientes por medio del DOCUMENTO del cliente.  - SIN FOR YA QUE ES UN DICCIONARIO
        # 2. Luego abrir una condicion donde si el DOCUMENTO del cliente no existe pasar el RAISE.
        # 3. Pero si el DOCUMENTO del cliente si se encuentra, retornarlo.

        buscar_cliente = self.clientes.get(documento)

        if buscar_cliente is None:
            raise ElementoNoEncontradoError(f"El cliente con el documento {documento} NO EXISTE.")

        return buscar_cliente

    def obtener_producto(self, codigo: str) -> Producto:

        # 1. Buscar el producto en el DICCIONARIO de productos por el CODIGO del producto.  - SIN FOR YA QUE ES UN DICCIONARIO
        # 2. Luego abrir una condicion donde si el CODIGO del producto no existe pasar por el RAISE.
        # 3. Pero si el CODIGO del producto existe, retornarlo.
        
        buscar_producto = self.productos.get(codigo)

        if buscar_producto is None:
            raise ElementoNoEncontradoError(f"El producto con el codigo {codigo} NO EXISTE.")

        return buscar_producto

    def emitir_comprobante(
        self, tipo: str, documento_cliente: str, items: list[DetalleItem], metodo_pago: str
    ) -> Comprobante:

        # 1. Una vez encontrado al cliente por medio del metodo OBTENER_CLIENTE.
        # 2. OJO: Pasar el tipo de comprobante a mayusculas, evita errores. (con OR) 
        # 3. Luego generar el numero de serie correlativo con una condicion (IF) que depende del tipo de comprobante (BOLETA o FACTURA).
        # 4. Se utiliza el metodo CREAR_COMPROBANTE de la clase ComprobanteFactory.
        # 5. Agregar el comprobante que fue creado a la LISTA de comprobantes.
        # 6. Por ultimo, retornar el comprobante que fue creado.

        cliente_encontrado = self.obtener_cliente(documento_cliente)

        tipo_comprobante = tipo.strip().upper()

        if tipo_comprobante == "1" or tipo_comprobante == "BOLETA":
            self._corr_boleta += 1
            numero_serie = f"B001-{str(self._corr_boleta).zfill(4)}"
        elif tipo_comprobante == "2" or tipo_comprobante == "FACTURA":
            self._corr_factura += 1
            numero_serie = f"F001-{str(self._corr_factura).zfill(4)}"
        else:
            raise DatoInvalidoError("El tipo de comprobante ingresado es INVALIDO.")

        comprobante_creado = ComprobanteFactory.crear_comprobante(tipo_comprobante, numero_serie, cliente_encontrado, items, metodo_pago)

        self.comprobantes.append(comprobante_creado)

        return comprobante_creado
