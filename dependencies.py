from database import get_db
from repository.productoRepository import ProductoRepository
from repository.loteRepository import LoteRepository
from persistence.unit_of_work import UnitOfWork
from service.productoService import ProductoService

def get_producto_service():

    conn, cursor = get_db()

    try:
        productoR = ProductoRepository(cursor)
        loteR = LoteRepository(cursor)
        uow = UnitOfWork(conn)
        productoS = ProductoService(productoR, loteR, uow)

        yield productoS #permite suspender la ejecucion de la def y continua posteriormente

    finally:
        cursor.close()
        conn.close()