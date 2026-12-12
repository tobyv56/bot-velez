class UnitOfWork:

    def __init__(self,conn):
        self.conn = conn

    def __enter__(self):
        return self

    def __exit__(self,exc_type,exc_value,traceback):

       if exc_type is None:
           self.conn.commit()
       else:
            self.conn.rollback()

       return False 

    #exc_type: representa el tipo de excepcion
    #exc_value: representa el valor de la execpcion
    #traceback: Contiene información sobre el recorrido de ejecución del código hasta que ocurrió la excepción.