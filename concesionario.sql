-- ============================================================
--  concesionario.sql  —  MySQL 8+
--  PROBLEMA ANTERIOR: el proyecto usaba SQLite (concesionario.db)
--  y nunca conectaba a MySQL. Ver instrucciones al final.
-- ============================================================

CREATE DATABASE IF NOT EXISTS concesionario
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE concesionario;

CREATE TABLE IF NOT EXISTS vehiculos (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    marca       VARCHAR(100) NOT NULL,
    modelo      VARCHAR(100) NOT NULL,
    precio      DECIMAL(15,2) NOT NULL,
    cilindraje  INT NOT NULL,
    color       VARCHAR(50),
    año         INT,
    estado      ENUM('disponible','vendido') NOT NULL DEFAULT 'disponible'
);

CREATE TABLE IF NOT EXISTS clientes (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nombre      VARCHAR(150) NOT NULL,
    documento   VARCHAR(20) NOT NULL UNIQUE,
    telefono    VARCHAR(20) NOT NULL,
    email       VARCHAR(100),
    direccion   VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS ventas (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente  INT NOT NULL,
    id_vehiculo INT NOT NULL,
    fecha_venta DATE NOT NULL,
    valor       DECIMAL(15,2) NOT NULL,
    notas       TEXT,
    FOREIGN KEY (id_cliente)  REFERENCES clientes(id),
    FOREIGN KEY (id_vehiculo) REFERENCES vehiculos(id)
);
