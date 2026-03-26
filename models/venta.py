from database import get_db

class Venta:

    @staticmethod
    def get_all():
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        cursor.execute('''
            SELECT v.id, v.fecha_venta, v.valor, v.notas,
                   c.nombre AS cliente_nombre, c.documento, c.telefono,
                   ve.marca, ve.modelo, ve.cilindraje, ve.color
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id
            JOIN vehiculos ve ON v.id_vehiculo = ve.id
            ORDER BY v.fecha_venta DESC
        ''')

        ventas = cursor.fetchall()
        conn.close()
        return ventas

    @staticmethod
    def get_by_id(id):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        cursor.execute('''
            SELECT v.*, c.nombre AS cliente_nombre, c.documento,
                   ve.marca, ve.modelo, ve.cilindraje
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id
            JOIN vehiculos ve ON v.id_vehiculo = ve.id
            WHERE v.id = %s
        ''', (id,))

        venta = cursor.fetchone()
        conn.close()
        return venta

    @staticmethod
    def create(id_cliente, id_vehiculo, fecha_venta, valor, notas=''):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        # Verificar disponibilidad del vehículo
        cursor.execute(
            "SELECT estado FROM vehiculos WHERE id = %s",
            (id_vehiculo,)
        )
        vehiculo = cursor.fetchone()

        if not vehiculo:
            conn.close()
            return False, "El vehículo no existe."

        if vehiculo['estado'] != 'disponible':
            conn.close()
            return False, "El vehículo no está disponible para la venta."

        # Insertar venta
        cursor.execute(
            "INSERT INTO ventas (id_cliente, id_vehiculo, fecha_venta, valor, notas) VALUES (%s,%s,%s,%s,%s)",
            (id_cliente, id_vehiculo, fecha_venta, valor, notas)
        )

        # Marcar vehículo como vendido
        cursor.execute(
            "UPDATE vehiculos SET estado = 'vendido' WHERE id = %s",
            (id_vehiculo,)
        )

        conn.commit()
        conn.close()
        return True, "Venta registrada exitosamente."

    @staticmethod
    def get_total_ingresos():
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT SUM(valor) FROM ventas")
        total = cursor.fetchone()[0]

        conn.close()
        return total or 0

    @staticmethod
    def get_count():
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM ventas")
        count = cursor.fetchone()[0]

        conn.close()
        return count

    @staticmethod
    def get_ventas_por_mes():
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        # 🔥 CAMBIO CLAVE: strftime → DATE_FORMAT
        cursor.execute('''
            SELECT DATE_FORMAT(fecha_venta, '%Y-%m') AS mes,
                   COUNT(*) AS cantidad,
                   SUM(valor) AS total
            FROM ventas
            GROUP BY mes
            ORDER BY mes DESC
            LIMIT 12
        ''')

        datos = cursor.fetchall()
        conn.close()
        return datos