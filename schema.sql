DROP TABLE IF EXISTS libros;
CREATE TABLE libros (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  titulo TEXT NOT NULL,
  autor TEXT NOT NULL,
  anio INTEGER,
  disponible BOOLEAN NOT NULL DEFAULT 1
);

DROP TABLE IF EXISTS usuarios;
CREATE TABLE usuarios (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT NOT NULL,
  correo TEXT NOT NULL
);

DROP TABLE IF EXISTS prestamos;
CREATE TABLE prestamos (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  id_libro INTEGER NOT NULL,
  id_usuario INTEGER NOT NULL,
  fecha_prestamo TEXT NOT NULL,
  fecha_devolucion TEXT,
  FOREIGN KEY (id_libro) REFERENCES libros (id),
  FOREIGN KEY (id_usuario) REFERENCES usuarios (id)
);
