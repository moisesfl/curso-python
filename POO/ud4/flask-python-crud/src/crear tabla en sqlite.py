import sqlite3

conexion = sqlite3.connect("clase.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alumnos (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    nombre TEXT DEFAULT NULL,
    email TEXT DEFAULT NULL
)
""")

conexion.commit()
conexion.close()


##Tabla en mysql

# CREATE SCHEMA IF NOT EXISTS `clase` DEFAULT CHARACTER SET utf8mb4;
# USE `clase`;

# CREATE TABLE IF NOT EXISTS `clase`.`alumnos` (
#   `id` INT NOT NULL AUTO_INCREMENT,
#   `nombre` VARCHAR(45) NULL DEFAULT NULL,
#   `email` VARCHAR(45) NULL DEFAULT NULL,
#   PRIMARY KEY (`id`)
# ) ENGINE = InnoDB
# DEFAULT CHARACTER SET = utf8mb4;

