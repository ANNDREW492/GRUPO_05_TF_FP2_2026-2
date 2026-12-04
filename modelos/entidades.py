from excepciones import DatoInvalidoError


class Cliente:
    def __init__(self, documento: str, nombre: str) -> None:
        # (Matthew): Validar que documento solo tenga dígitos (8 o 11)
        # y que nombre no esté vacío. Si falla, lanzar DatoInvalidoError.
        # Guardar self.documento y self.nombre.
        raise NotImplementedError("Matthew: implementar __init__ de Cliente")


class Producto:
    def __init__(self, codigo: str, nombre: str, precio_unitario: float) -> None:
        # (Matthew): Validar código y nombre no vacíos, y precio_unitario > 0.
        # Si falla, lanzar DatoInvalidoError.
        # Guardar self.codigo, self.nombre y self.precio_unitario.
        raise NotImplementedError("Matthew: implementar __init__ de Producto")


class DetalleItem:
    def __init__(self, producto: Producto, cantidad: int) -> None:
        # (Matthew): Validar que cantidad sea entero > 0.
        # Si falla, lanzar DatoInvalidoError.
        # Guardar self.producto y self.cantidad.
        raise NotImplementedError("Matthew: implementar __init__ de DetalleItem")

    def calcular_importe(self) -> float:
        # (Matthew): Retornar self.producto.precio_unitario * self.cantidad
        raise NotImplementedError("Matthew: implementar calcular_importe")
