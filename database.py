import os
import mysql.connector

# ─────────────────────────────────────────────────────────────────
# CONFIGURACIÓN MYSQL LOCAL (SIN CONTRASEÑA)
# ─────────────────────────────────────────────────────────────────

MYSQL_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '',  # ← VACÍO porque no tienes contraseña
    'database': 'concesionario',
    'charset': 'utf8mb4'
}

# ─────────────────────────────────────────────────────────────────
# CONEXIÓN
# ─────────────────────────────────────────────────────────────────

def get_db():
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print("❌ Error conectando a MySQL:", err)
        raise

# ─────────────────────────────────────────────────────────────────
# INICIALIZAR BASE DE DATOS
# ─────────────────────────────────────────────────────────────────

def init_db():
    try:
        conn = get_db()
        cursor = conn.cursor()

        sql_path = os.path.join(os.path.dirname(__file__), 'concesionario.sql')

        with open(sql_path, 'r', encoding='utf-8') as f:
            sql_script = f.read()

        for stmt in sql_script.split(';'):
            stmt = stmt.strip()
            if stmt:
                try:
                    cursor.execute(stmt)
                except Exception as e:
                    print("⚠️ Error en sentencia:", e)

        conn.commit()
        conn.close()

        print("✅ Base de datos MySQL inicializada correctamente.")

    except Exception as e:
        print("❌ Error inicializando la base de datos:", e)