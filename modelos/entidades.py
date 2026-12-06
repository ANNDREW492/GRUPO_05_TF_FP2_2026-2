from excepciones import DatoInvalidoError


class Cliente:
    def __init__(self, documento: str, nombre: str) -> None:
        if not isinstance(documento, str) or not documento.isdigit() or not documento.isascii():
            raise DatoInvalidoError("El documento debe contener solo dígitos.")
        if len(documento) not in (8, 11):
            raise DatoInvalidoError("El documento debe tener 8 dígitos (DNI) o 11 dígitos (RUC).")
        if not isinstance(nombre, str) or not nombre.strip():
            raise DatoInvalidoError("El nombre del cliente no puede estar vacío.")
        self.documento = documento
        self.nombre = nombre.strip()


class Producto:
    def __init__(self, codigo: str, nombre: str, precio_unitario: float) -> None:
        if not isinstance(codigo, str) or not codigo.strip():
            raise DatoInvalidoError("El código del producto no puede estar vacío.")
        if not isinstance(nombre, str) or not nombre.strip():
            raise DatoInvalidoError("El nombre del producto no puede estar vacío.")
        if (
            isinstance(precio_unitario, bool)
            or not isinstance(precio_unitario, (int, float))
            or precio_unitario <= 0
        ):
            raise DatoInvalidoError("El precio unitario debe ser mayor a cero.")
        self.codigo = codigo.strip()
        self.nombre = nombre.strip()
        self.precio_unitario = float(precio_unitario)


class DetalleItem:
    def __init__(self, producto: Producto, cantidad: int) -> None:
        if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad <= 0:
            raise DatoInvalidoError("La cantidad debe ser un número entero mayor a cero.")
        self.producto = producto
        self.cantidad = cantidad

    def calcular_importe(self) -> float:
        return self.producto.precio_unitario * self.cantidad
