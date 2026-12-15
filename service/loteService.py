from datetime import date

from exceptions import ValidationError,NotFoundError,ConflictError

class LoteService:

    def __init__(self,producto_repository,lote_repository,uow):
        self.producto_repository = producto_repository
        self.lote_repository     = lote_repository
        self.uow                 = uow

    #def internas

    def _validar_cantidad(self, cantidad,minimo=0):
        
        if cantidad < minimo:
            raise ValidationError("error: cantidad invalida")
        
    def _validar_id(self, id_entidad):

        if id_entidad <= 0:
            raise ValidationError("error: id invalido")
    
    def _verificar_producto(self, producto_id):
        
        if self.producto_repository.buscar_por_id(producto_id) is None:
            raise NotFoundError("error: producto no encontrado")

    def _verificar_lote_afectado(self, resultado):

        if not resultado:
            raise NotFoundError("error: el lote no existe")
    
    def crear_lote(self, lote):

        self._validar_cantidad(lote.cantidad, minimo=1)

        if lote.vencimiento < date.today():
            raise ValidationError("El lote está vencido")

        with self.uow:

            self._verificar_producto(lote.producto_id)

            lote_id = self.lote_repository.crear_lote(lote)

        return lote_id

    def consultar_lotes(self, producto_id):

        self._validar_id(producto_id)

        with self.uow:

            self._verificar_producto(producto_id)

            lotes = self.lote_repository.consultar_lote(producto_id)

        return lotes

    def actualizar_cantidad(self, lote_id, cantidad):

        self._validar_id(lote_id)
        self._validar_cantidad(cantidad)

        with self.uow:

            actualizado = self.lote_repository.actualizar_cantidad(lote_id,cantidad)

            self._verificar_lote_afectado(actualizado)

        return actualizado

    def eliminar_lote(self, lote_id):

        self._validar_id(lote_id)

        with self.uow:

            eliminado = self.lote_repository.eliminar_lote(lote_id)

            self._verificar_lote_afectado(eliminado)

        return eliminado

    def consultar_stock_actual(self, producto_id):

        self._validar_id(producto_id)

        with self.uow:

            self._verificar_producto(producto_id)
            stock = self.lote_repository.consultar_stock_actual(producto_id)

        return stock

    def consultar_proximos_vencimientos(self, dias=30):

        if dias < 0:
            raise ValidationError("error: dias invalido")

        with self.uow:

            vencimientos = self.lote_repository.consultar_proximos_vencimientos(dias)

        return vencimientos