from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class ProductoEntrada(BaseModel):

    nombre: str
    precio: Decimal
    marca: str
    codigo: str

class ProductoSalida(ProductoEntrada):
    id: int

class PrecioEntrada(BaseModel): #pongo como parametro el basemodel asi solo exige el precio, esta clase es ideal para los ends de actualizar precio
    precio : Decimal

class ProductoConLoteEntrada(BaseModel):
    productoEntrada : ProductoEntrada
    cantidad : int
    vencimiento : date