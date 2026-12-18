import pytest
from unittest.mock import Mock, MagicMock

from service.productoService import ProductoService
from service.loteService import LoteService


@pytest.fixture #indica que es para una dependencia
def dependencias():
    productoR = Mock()
    loteR = Mock()
    uow = MagicMock()

    return productoR, loteR, uow


@pytest.fixture #indica que es para una dependencia
def producto_service(dependencias):
    productoR, loteR, uow = dependencias

    return ProductoService(productoR, loteR, uow)


@pytest.fixture #indica que es para una dependencia
def lote_service(dependencias):
    productoR, loteR, uow = dependencias

    return LoteService(productoR, loteR, uow)