from fastapi import APIRouter, Depends
from dependencies import get_producto_service

from service.productoService import ProductoService
from schemas.producto_schema import ProductoSalida
from schemas.producto_schema import ProductoEntrada
from schemas.producto_schema import ProductoConLoteEntrada
from schemas.producto_schema import PrecioEntrada

from models.producto import Producto

router = APIRouter(
    prefix="/productos",
    tags=["Productos"]
)

@router.get("", response_model=list[ProductoSalida])
def consultar_productos(
    service: ProductoService = Depends(get_producto_service)
):

  return service.consultar_productos()

@router.get("/buscar", response_model=list[ProductoSalida])
def buscar_por_nombre(
  nombre: str, 
  limite : int = 50,
  offset : int = 0,
  service : ProductoService = Depends(get_producto_service)
):
  
  return service.buscar_por_nombre(nombre,limite,offset)

@router.get("/{id}", response_model=ProductoSalida)
def buscar_por_id(
  id: int,
  service : ProductoService = Depends(get_producto_service)
):

  return service.buscar_por_id(id)

@router.get("/codigo/{codigo}", response_model=ProductoSalida)
def buscar_por_codigo(
  codigo: str,
  service : ProductoService = Depends(get_producto_service)
):

  return service.buscar_por_codigo(codigo)

@router.post("", status_code=201)
def crear_producto(
    datos: ProductoEntrada,
    service: ProductoService = Depends(get_producto_service)
):

    producto = Producto(datos.nombre,datos.precio,datos.marca,datos.codigo)

    id_producto = service.crear_producto(producto)
    
    return {"id": id_producto}

@router.post("/con-lote", status_code=201)
def crear_producto_con_lote(
    datos: ProductoConLoteEntrada,
    service: ProductoService = Depends(get_producto_service)
):

    producto = Producto(
        nombre=datos.productoEntrada.nombre,
        precio=datos.productoEntrada.precio,
        marca=datos.productoEntrada.marca,
        codigo=datos.productoEntrada.codigo
    )

    id_producto = service.registrar_producto_con_lote(
        producto,
        datos.cantidad,
        datos.vencimiento
    )

    return {"id": id_producto}

@router.patch("/{producto_id}/precio", status_code=200)
def actualizar_precio(
    producto_id : int,
    datos : PrecioEntrada,
    service: ProductoService = Depends(get_producto_service)
):

  return service.actualizar_precio(producto_id,datos.precio)

@router.delete("/{producto_id}", status_code=200)
def eliminar_producto(
    producto_id : int,
    service: ProductoService = Depends(get_producto_service)
):

    return service.eliminar_producto(producto_id)