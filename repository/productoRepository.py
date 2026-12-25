class ProductoRepository:

    def __init__(self,cursor):
        self.cursor = cursor

    def crear_producto(self, producto):

        self.cursor.execute(
            """
            INSERT INTO producto (
                nombre_producto,
                precio,
                marca,
                codigo
            )
            VALUES (%s, %s, %s, %s)
            RETURNING id
            """,
            (
                producto.nombre,
                producto.precio,
                producto.marca,
                producto.codigo
            )
        )

        return self.cursor.fetchone()["id"]
    
    def consultar_producto(self, limite=50, offset=0):

        self.cursor.execute(
            """
            SELECT id, nombre_producto, precio, marca, codigo
            FROM producto
            ORDER BY nombre_producto ASC, id ASC
            LIMIT %s OFFSET %s
            """,
            (limite, offset)
        )

        return self.cursor.fetchall()

    def buscar_por_codigo(self,codigo):

        self.cursor.execute(
                    """
                    SELECT
                        id,
                        nombre_producto,
                        precio,
                        marca,
                        codigo
                    FROM producto
                    WHERE codigo = %s
                    """,(codigo,)
        )

        return self.cursor.fetchone()

    def buscar_por_nombre(self, nombreProducto, limite=50, offset=0):

        self.cursor.execute(
            """
            SELECT
                id,
                nombre_producto,
                precio,
                marca,
                codigo
            FROM producto
            WHERE nombre_producto ILIKE %s
            ORDER BY nombre_producto ASC, id ASC
            LIMIT %s OFFSET %s
            """,
            (f"%{nombreProducto}%", limite, offset)
        )

        return self.cursor.fetchall()

    def buscar_por_id(self, id):
        self.cursor.execute(
            """
            SELECT
                id,
                nombre_producto AS nombre, 
                precio,
                marca,
                codigo
            FROM producto
            WHERE id = %s
            """,
            (id,) #el renombre sirve asi respeta el schema
        )

        return self.cursor.fetchone()

    def actualizar_precio(self,precio,id_producto):
        self.cursor.execute(
            """
            UPDATE producto
            SET precio = %s
            WHERE id = %s
            """,
            (precio,id_producto,)
        )

        return self.cursor.rowcount > 0  #verifica si afecto al menos una fila en la bdd

    def eliminar_producto(self, id_producto):
        
        self.cursor.execute(
            """
            DELETE FROM producto
            WHERE id = %s
            """,
            (id_producto,)
        )

        return self.cursor.rowcount > 0

        