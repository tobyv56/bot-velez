from datetime import date
from models.lote import Lote

from exceptions import NotFoundError, ValidationError, ConflictError

class ProductoService:

    def __init__(self,producto_repository,lote_repository,uow):
        self.producto_repository = producto_repository
        self.lote_repository = lote_repository
        self.uow = uow

    def _crear_producto(self,producto):

        if producto.precio < 0:
            raise ValidationError("error: precio negativo")

        if not producto.nombre or not producto.nombre.strip():
            raise ValidationError("error: nombre de producto invalido")

        if not producto.codigo or not producto.codigo.strip():
            raise ValidationError("error: codigo de barra invalido")

        if self.producto_repository.buscar_por_codigo(producto.codigo):
            raise ConflictError("error: producto existente")

        return self.producto_repository.crear_producto(producto)

    def crear_producto(self,producto):

        with self.uow:
            return self._crear_producto(producto)

    def actualizar_precio(self, producto_id, precio):

        if precio < 0:
            raise ValidationError("Precio negativo")
       
        with self.uow:
            
            actualizado = self.producto_repository.actualizar_precio(
                producto_id, precio
            )

            if not actualizado:
                raise NotFoundError("Producto no encontrado")

        return actualizado

    def eliminar_producto(self,producto_id):

        with self.uow:
            if self.lote_repository.consultar_lote(producto_id):
                        raise ConflictError("error: el producto tiene un lote asociado")
            
            eliminado =  self.producto_repository.eliminar_producto(producto_id)
        
            if not eliminado:
                raise NotFoundError("error: el producto no existe")

        return eliminado
        
    def buscar_por_codigo(self, codigo):

        if not codigo or not codigo.strip():
            raise ValidationError("error: codigo invalido")

        buscado = self.producto_repository.buscar_por_codigo(codigo)

        if not buscado:
            raise NotFoundError("error: producto no encontrado")

        return buscado

    def buscar_por_id(self, producto_id):
        
        if producto_id <= 0:
            raise ValidationError("error: id invalido")

        buscado = self.producto_repository.buscar_por_id(producto_id)

        if buscado is None:
            raise NotFoundError("error: producto no encontrado")

        return buscado

    def buscar_por_nombre(self, nombre, limite=50, offset=0):

        if not nombre or not nombre.strip():
            raise ValidationError("error: nombre del producto invalido")

        self._validar_paginacion(limite,offset)

        return self.producto_repository.buscar_por_nombre(nombre,limite,offset)

    def consultar_productos(self, limite=50, offset=0):

       self._validar_paginacion(limite,offset)

       return self.producto_repository.consultar_producto(limite,offset)

    def _validar_paginacion(self, limite, offset): #_ indica que solo se usa internamente de la clase 

        if limite < 1 or limite > 100:
            raise ValidationError("error: limite invalido")

        if offset < 0:
            raise ValidationError("error: offset invalido")

    def registrar_producto_con_lote(self, producto, cantidad, vencimiento):

        if cantidad <= 0:
            raise ValidationError("error: cantidad de producto invalida") 

        if vencimiento < date.today():
            raise ValidationError("error: el lote esta vencido")

        with self.uow:

            producto_id = self._crear_producto(producto)

            lote = Lote(producto_id, cantidad, vencimiento)

            self.lote_repository.crear_lote(lote)

        return producto_id

