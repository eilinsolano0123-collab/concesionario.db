from database import get_db

class Cliente:

    @staticmethod
    def get_all(nombre=None, documento=None, telefono=None):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM clientes WHERE 1=1"
        params = []

        if nombre:
            query += " AND nombre LIKE %s"
            params.append(f"%{nombre}%")
        if documento:
            query += " AND documento LIKE %s"
            params.append(f"%{documento}%")
        if telefono:
            query += " AND telefono LIKE %s"
            params.append(f"%{telefono}%")

        query += " ORDER BY nombre"

        cursor.execute(query, params)
        clientes = cursor.fetchall()

        conn.close()
        return clientes

    @staticmethod
    def get_by_id(id):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM clientes WHERE id = %s", (id,)
        )
        cliente = cursor.fetchone()

        conn.close()
        return cliente

    @staticmethod
    def create(nombre, documento, telefono, email, direccion):
        conn = get_db()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO clientes (nombre, documento, telefono, email, direccion) VALUES (%s,%s,%s,%s,%s)",
                (nombre, documento, telefono, email, direccion)
            )
            conn.commit()

            if cursor.rowcount == 0:
                return False, "No se pudo insertar el cliente."

            return True, "Cliente registrado exitosamente."

        except Exception as e:
            return False, f"Error al crear cliente: {str(e)}"

        finally:
            conn.close()

    @staticmethod
    def update(id, nombre, documento, telefono, email, direccion):
        conn = get_db()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "UPDATE clientes SET nombre=%s, documento=%s, telefono=%s, email=%s, direccion=%s WHERE id=%s",
                (nombre, documento, telefono, email, direccion, id)
            )
            conn.commit()

            if cursor.rowcount == 0:
                return False, "No se encontró el cliente para actualizar."

            return True, "Cliente actualizado exitosamente."

        except Exception as e:
            return False, f"Error al actualizar: {str(e)}"

        finally:
            conn.close()

    @staticmethod
    def delete(id):
        conn = get_db()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "SELECT id FROM ventas WHERE id_cliente = %s", (id,)
            )
            ventas = cursor.fetchone()

            if ventas:
                return False, "No se puede eliminar, tiene ventas asociadas."

            cursor.execute(
                "DELETE FROM clientes WHERE id = %s", (id,)
            )
            conn.commit()

            if cursor.rowcount == 0:
                return False, "No se encontró el cliente."

            return True, "Cliente eliminado correctamente."

        except Exception as e:
            return False, f"Error al eliminar: {str(e)}"

        finally:
            conn.close()

    @staticmethod
    def get_count():
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM clientes")
        count = cursor.fetchone()[0]

        conn.close()
        return count