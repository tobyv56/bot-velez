from exceptions      import NotFoundError,ConflictError
import pytest

from models.producto import Producto
from models.lote     import Lote

from datetime        import date, timedelta

def test_busco_un_producto_pero_no_existe(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    productoR.buscar_por_id.return_value = None

    with pytest.raises(NotFoundError):
        producto_service.buscar_por_id(14)

    productoR.buscar_por_id.assert_called_once_with(14)

def test_ActualizaUnProductoPeroNoExiste(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    productoR.actualizar_precio.return_value = None

    with pytest.raises(NotFoundError):
        producto_service.actualizar_precio(14,3000.0)

    productoR.actualizar_precio.assert_called_once_with(14,3000.0)

def test_elimina_un_producto_pero_no_existe(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    loteR.consultar_lote.return_value = []
    productoR.eliminar_producto.return_value = False

    with pytest.raises(NotFoundError):
        producto_service.eliminar_producto(23)

    productoR.eliminar_producto.assert_called_once_with(23)

def test_SeRegistraUnProductoDuplicado(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    producto1 = Producto("Pepsi 2L", 2500.0, "Pepsi", "7791234567890")

    with pytest.raises(ConflictError):
        producto_service.crear_producto(producto1)
    
    productoR.crear_producto.assert_not_called() #pregunta si fue llamando otra vez este mensaje

def test_SeEliminaUnProductoConLotesAsociados(producto_service, dependencias):

    productoR, loteR, uow = dependencias
    
    producto1 = Producto("Pepsi 2L", 2500.0, "Pepsi", "7791234567890")
    lote1 = Lote(1, 50, date.today() + timedelta(days=30))

    loteR.consultar_lote.return_value = [lote1]

    with pytest.raises(ConflictError):
        producto_service.eliminar_producto(1)
    
    productoR.eliminar_producto.assert_not_called()

def test_se_crea_un_producto_valido(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    producto1 = Producto("Pepsi 1.5L", 2500.0, "Pepsi", "7791234567890")

    productoR.buscar_por_codigo.return_value = None
    productoR.crear_producto.return_value    = 1

    resultado = producto_service.crear_producto(producto1)

    assert resultado == 1

    productoR.crear_producto.assert_called_once_with(producto1)

def test_se_busca_un_producto_existente(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    producto_esperado = {
        "id": 1,
        "nombre": "Pepsi 1.5L",
        "precio": 2500.0,
        "marca": "Pepsi",
        "codigo": "7791234567890"
    }

    productoR.buscar_por_id.return_value = producto_esperado

    resultado = producto_service.buscar_por_id(1)

    assert resultado == producto_esperado

    productoR.buscar_por_id.assert_called_once_with(1)

#@pytest.mark.parametrize permite ejecutar un test varias veces con distintos valores

def test_se_actualiza_el_precio_del_producto_correctamente(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    productoR.actualizar_precio.return_value = True

    resultado = producto_service.actualizar_precio(1, 3200.0)

    assert resultado is True

    productoR.actualizar_precio.assert_called_once_with(1, 3200.0)

def test_elimina_un_producto_sin_lote(producto_service, dependencias):

    productoR, loteR, uow = dependencias

    productoR.eliminar_producto.return_value = True
    loteR.consultar_lote.return_value = []

    resultado = producto_service.eliminar_producto(20)

    assert resultado is True

    productoR.eliminar_producto.assert_called_once_with(20)
    loteR.consultar_lote.assert_called_once_with(20)