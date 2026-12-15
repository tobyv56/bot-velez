from fastapi import APIRouter, Depends
from dependencies import get_lote_service
from service.loteService import LoteService

from schemas.lote_schema import LoteSalida,LoteEntrada,CantidadEntrada

from models.lote import Lote

router = APIRouter(
    prefix="/lotes",
    tags=["Lotes"]
)

@router.get("/producto/{producto_id}", response_model=list[LoteSalida])
def consultar_lotes(
    producto_id : int,
    service : LoteService = Depends(get_lote_service)
):

    return service.consultar_lotes(producto_id)

@router.get("/stock/{producto_id}")
def consultar_stock_actual(
    producto_id : int,
    service : LoteService = Depends(get_lote_service)
):

    return service.consultar_stock_actual(producto_id)

@router.get("/vencimientos", response_model=list[LoteSalida])
def consultar_proximos_vencimientos(
    dias: int = 30,
    service : LoteService = Depends(get_lote_service)
):

    return service.consultar_proximos_vencimientos(dias)

@router.post("", status_code=201)
def crear_lote(
    datos: LoteEntrada,
    service : LoteService = Depends(get_lote_service)
):

    lote = Lote(datos.producto_id,datos.cantidad,datos.vencimiento)

    lote_id = service.crear_lote(lote)

    return {"id" : lote_id}

@router.patch("/{lote_id}/cantidad", status_code=200)
def actualizar_cantidad(
    datos: CantidadEntrada,
    lote_id: int,
    service : LoteService = Depends(get_lote_service)
):

    return service.actualizar_cantidad(lote_id,datos.cantidad)

@router.delete("/{lote_id}", status_code=200)
def eliminar_lote(
    lote_id : int,
    service : LoteService = Depends(get_lote_service)
):

    return service.eliminar_lote(lote_id)