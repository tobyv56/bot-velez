from models.producto import Producto

from service.productoService import ProductoService

from exceptions import ValidationError

from unittest.mock import Mock, MagicMock
import pytest

from datetime import date , timedelta

def test001_ElIdDeUnProductoEsInvalido():

    productoR = Mock()
    loteR = Mock()
    uow = MagicMock()

    pservice = ProductoService(productoR, loteR, uow)

    with pytest.raises(ValidationError):
        pservice.buscar_por_id(-5)

def test002_ElPrecioDeUnProductoEsNegativo():

    productoR = Mock()
    loteR = Mock()
    uow = MagicMock()
    
    pservice = ProductoService(productoR, loteR, uow)
    producto = Producto("pepsi 2l",-2000.0,"pepsi","395997979094")

    with pytest.raises(ValidationError):
        pservice.crear_producto(producto)

def test003_ElCodigoDeBarraDeUnProductoEsInvalido():

    productoR = Mock()
    loteR = Mock()
    uow = MagicMock()
        
    pservice = ProductoService(productoR, loteR, uow)
    producto = Producto("pepsi 2l",2000.0,"pepsi","")

    with pytest.raises(ValidationError): #probamos si manda el tipo de excepcion que mandamos
        pservice.crear_producto(producto)

def test004_ElNombreDelProductoEsInvalido():

    productoR = Mock()
    loteR = Mock()
    uow = MagicMock()
        
    pservice = ProductoService(productoR, loteR, uow)
    producto = Producto("",2000.0,"pepsi","8458945094")

    with pytest.raises(ValidationError): 
        pservice.crear_producto(producto)

def test005_SeRegistraUnOffsetNegativo():

    productoR = Mock()
    loteR = Mock()
    uow = MagicMock()
            
    pservice = ProductoService(productoR, loteR, uow)
    
    with pytest.raises(ValidationError): 
        pservice.buscar_por_nombre("pepsi 2l", 50,-60)

def test006_SeRegistraUnLimiteNegativo():

    productoR = Mock()
    loteR = Mock()
    uow = MagicMock()
                
    pservice = ProductoService(productoR, loteR, uow)
        
    with pytest.raises(ValidationError): 
        pservice.buscar_por_nombre("pepsi 2l", -50,60)

