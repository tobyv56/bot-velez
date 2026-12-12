class LoteRepository:

    def __init__(self,cursor):
        self.cursor = cursor

    def crear_lote(self,lote):

        self.cursor.execute(
                    """
                    INSERT INTO lote (
                        id
                        producto_id,
                        cantidad,
                        vencimiento
                    )
                    VALUES (%s, %s, %s)
                    RETURNING id 
                    """,
                    (
                       lote.producto_id,
                       lote.cantidad,
                       lote.vencimiento
                    )
                )

        return self.cursor.fetchone()["id"] #recupero la id del lote creado

    def consultar_lote(self, producto_id):

        self.cursor.execute(
                    """
                    SELECT
                        id,
                        producto_id,
                        cantidad,
                        vencimiento
                    FROM lote
                    WHERE producto_id = %s
                    ORDER BY vencimiento ASC
                    """,
                    (producto_id,)   
                ),
       
        
        return self.cursor.fetchall()

    def eliminar_lote(self, lote_id):

        self.cursor.execute(
            """
            DELETE FROM lote
            WHERE id = %s
            """,
            (lote_id,)
        )

        return self.cursor.rowcount > 0

    def actualizar_cantidad(self,cantidad,id):

        self.cursor.execute(
            """
            UPDATE lote
            SET cantidad = %s
            WHERE id = %s
            """,
            (cantidad,id,)
        )

        return self.cursor.rowcount > 0

    def consultar_stock_actual(self,producto_id):

        self.cursor.execute(
            """
            SELECT COALESCE(SUM(cantidad), 0) AS stock_total AS stock_total FROM lote
            WHERE producto_id = %s
            """,
            (producto_id,)
        )

        return self.cursor.fetchone()["stock_total"]

    def consultar_proximos_vencimientos(self, dias):

        self.cursor.execute(
            """
            SELECT id, producto_id, cantidad, vencimiento
            FROM lote
            WHERE vencimiento BETWEEN CURRENT_DATE
                              AND CURRENT_DATE + %s
            AND cantidad > 0
            ORDER BY vencimiento ASC
            """,
            (dias,)
        )

        return self.cursor.fetchall()