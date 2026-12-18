from models.lote import Lote
from exceptions import ValidationError
from datetime import date, timedelta
import pytest


def test_id_lote_invalido(lote_service):

    with pytest.raises(ValidationError):
        lote_service.eliminar_lote(-4)


def test_cantidad_lote_invalida(lote_service):

    lote = Lote(1, 10, date.today() - timedelta(days=1))

    with pytest.raises(ValidationError):
        lote_service.crear_lote(lote)


def test_registrar_lote_vencido(lote_service):

    lote = Lote(1, 10, date.today() - timedelta(days=1))

    with pytest.raises(ValidationError):
        lote_service.crear_lote(lote)


def test_cantidad_dias_negativa(lote_service):

    with pytest.raises(ValidationError):
        lote_service.consultar_proximos_vencimientos(-3)