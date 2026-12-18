from exceptions      import NotFoundError,ConflictError
import pytest

from models.producto import Producto
from models.lote     import Lote

from datetime        import date, timedelta

def test_SeCreaUnLoteConUnProductoInexistente(lote_service, dependencias):

    productoR, loteR, uow = dependencias
    lote1 = Lote(1, 50, date.today() + timedelta(days=30))

    productoR.buscar_por_id.return_value = None

    with pytest.raises(NotFoundError):
        lote_service.crear_lote(lote1)

    productoR.buscar_por_id.assert_called_once_with(1)

#Failed: DID NOT RAISE (excepcion): que no largo la excepcion esperada

def test_SeActualizaUnLoteInxesistente(lote_service, dependencias):

    productoR, loteR, uow = dependencias

    loteR.actualizar_cantidad.return_value = False

    with pytest.raises(NotFoundError):
        lote_service.actualizar_cantidad(2,31)

    loteR.actualizar_cantidad.assert_called_once_with(2,31)

def test_EliminaUnLoteInexistente(lote_service, dependencias):

    productoR, loteR, uow = dependencias

    loteR.eliminar_lote.return_value = False

    with pytest.raises(NotFoundError):
        lote_service.eliminar_lote(1)

    loteR.eliminar_lote.assert_called_once_with(1)