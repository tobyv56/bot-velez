from database import get_db

from repository.productoRepository import ProductoRepository
from repository.loteRepository import LoteRepository

from persistence.unit_of_work import UnitOfWork

from service.productoService import ProductoService
from service.loteService import LoteService

from fastapi import Depends

def get_repositories():

    conn, cursor = get_db()

    try:
        productoR = ProductoRepository(cursor)
        loteR = LoteRepository(cursor)
        uow = UnitOfWork(conn)

        yield productoR, loteR, uow

    finally:
        cursor.close()
        conn.close()
        
def get_producto_service(repositories = Depends(get_repositories)):

    productoR, loteR, uow = repositories

    return ProductoService(productoR, loteR, uow)
        

def get_lote_service(repositories = Depends(get_repositories)):

    productoR, loteR, uow = repositories

    return LoteService(productoR,loteR,uow)