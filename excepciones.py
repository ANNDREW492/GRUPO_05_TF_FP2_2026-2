class FacturacionError(Exception):
    """Excepción base del sistema de facturación."""


class DatoInvalidoError(FacturacionError):
    """Se lanza cuando un dato ingresado no cumple el formato o rango válido."""


class ElementoNoEncontradoError(FacturacionError):
    """Se lanza cuando no se encuentra un cliente, producto o comprobante."""


class OperacionNoPermitidaError(FacturacionError):
    """Se lanza cuando se intenta una operación prohibida por regla de negocio."""
