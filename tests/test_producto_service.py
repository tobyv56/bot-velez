from models.producto import Producto

from exceptions import ValidationError

import pytest

from datetime import date , timedelta

def test001_ElIdDeUnProductoEsInvalido(producto_service):

    with pytest.raises(ValidationError):
        producto_service.buscar_por_id(-5)

def test002_ElPrecioDeUnProductoEsNegativo(producto_service):

    producto = Producto("pepsi 2l",-2000.0,"pepsi","395997979094")

    with pytest.raises(ValidationError):
        producto_service.crear_producto(producto)

def test003_ElCodigoDeBarraDeUnProductoEsInvalido(producto_service):
    
    producto = Producto("pepsi 2l",2000.0,"pepsi","")

    with pytest.raises(ValidationError): #probamos si manda el tipo de excepcion que mandamos
        producto_service.crear_producto(producto)

def test004_ElNombreDelProductoEsInvalido(producto_service):
        
    producto = Producto("",2000.0,"pepsi","8458945094")

    with pytest.raises(ValidationError): 
        producto_service.crear_producto(producto)

def test005_SeRegistraUnOffsetNegativo(producto_service):
    
    with pytest.raises(ValidationError): 
        producto_service.buscar_por_nombre("pepsi 2l", 50,-60)

def test006_SeRegistraUnLimiteNegativo(producto_service):
        
    with pytest.raises(ValidationError): 
        producto_service.buscar_por_nombre("pepsi 2l", -50,60)

