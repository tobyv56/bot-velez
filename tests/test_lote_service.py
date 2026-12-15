from models.lote import Lote

from service.loteService import LoteService

from exceptions import ValidationError

from unittest.mock import Mock, MagicMock
import pytest

from datetime import date , timedelta

def test001_ElIdDeUnLoteEsInvalido(lservice, dependencias):

    productoR, loteR, uow = dependencias

    with pytest.raises(ValidationError):
        lservice.eliminar_lote(-4)

def test002_LaCantidadDeUnLoteEsInvalido(lservice, dependencias):

    productoR, loteR, uow = dependencias

    lote = Lote(1,-3, date(2027, 10, 20))
    
    with pytest.raises(ValidationError):
        lservice.crear_lote(lote)

def test003_SeRegistraUnLoteVencido(lservice, dependencias):

    productoR, loteR, uow = dependencias
    
    lote = Lote(1,-3, Lote(1, 10, date.today() - timedelta(days=1)))
        
    with pytest.raises(ValidationError):
        lservice.crear_lote(lote)

def test004_SeRegistraUnaCantidadDeDiasNegativa(lservice, dependencias):  

    productoR, loteR, uow = dependencias
            
    with pytest.raises(ValidationError):
        lservice.consultar_proximos_vencimientos(-3)