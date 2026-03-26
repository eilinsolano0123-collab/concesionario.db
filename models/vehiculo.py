from database import get_db

class Vehiculo:

    @staticmethod
    def get_all(marca=None, modelo=None, precio_min=None, precio_max=None, estado=None):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM vehiculos WHERE 1=1"
        params = []

        if marca:
            query += " AND marca LIKE %s"
            params.append(f"%{marca}%")
        if modelo:
            query += " AND modelo LIKE %s"
            params.append(f"%{modelo}%")
        if precio_min:
            query += " AND precio >= %s"
            params.append(precio_min)
        if precio_max:
            query += " AND precio <= %s"
            params.append(precio_max)
        if estado:
            query += " AND estado = %s"
            params.append(estado)

        query += " ORDER BY marca, modelo"

        cursor.execute(query, params)
        vehiculos = cursor.fetchall()

        conn.close()
        return vehiculos

    @staticmethod
    def get_by_id(id):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM vehiculos WHERE id = %s", (id,))
        vehiculo = cursor.fetchone()

        conn.close()
        return vehiculo

    @staticmethod
    def create(marca, modelo, precio, cilindraje, color, año, estado='disponible'):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO vehiculos (marca, modelo, precio, cilindraje, color, año, estado) VALUES (%s,%s,%s,%s,%s,%s,%s)",
            (marca, modelo, precio, cilindraje, color, año, estado)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def update(id, marca, modelo, precio, cilindraje, color, año, estado):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE vehiculos SET marca=%s, modelo=%s, precio=%s, cilindraje=%s, color=%s, año=%s, estado=%s WHERE id=%s",
            (marca, modelo, precio, cilindraje, color, año, estado, id)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def delete(id):
        conn = get_db()
        cursor = conn.cursor()

        # Verificar si tiene ventas asociadas
        cursor.execute("SELECT id FROM ventas WHERE id_vehiculo = %s", (id,))
        ventas = cursor.fetchone()

        if ventas:
            conn.close()
            return False

        cursor.execute("DELETE FROM vehiculos WHERE id = %s", (id,))
        conn.commit()
        conn.close()
        return True

    @staticmethod
    def get_disponibles():
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM vehiculos WHERE estado = 'disponible' ORDER BY marca")
        vehiculos = cursor.fetchall()

        conn.close()
        return vehiculos

    @staticmethod
    def marcar_vendido(id):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("UPDATE vehiculos SET estado = 'vendido' WHERE id = %s", (id,))
        conn.commit()
        conn.close()

    @staticmethod
    def get_marcas():
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT DISTINCT marca FROM vehiculos ORDER BY marca")
        marcas = cursor.fetchall()

        conn.close()
        return [m[0] for m in marcas]

    @staticmethod
    def get_costo_inventario():
        """Suma del precio de todas las motos disponibles"""
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT SUM(precio) FROM vehiculos WHERE estado = 'disponible'")
        total = cursor.fetchone()[0]

        conn.close()
        return total or 0