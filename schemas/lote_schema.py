from pydantic import BaseModel
from datetime import date

class LoteEntrada(BaseModel):
    producto_id : int
    cantidad : int 
    vencimiento : date

class LoteSalida(LoteEntrada):
    id : int

class CantidadEntrada(BaseModel):
    cantidad : int

