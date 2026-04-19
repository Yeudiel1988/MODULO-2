CREATE TABLE IF NOT EXISTS libros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    genero TEXT NOT NULL,
    estado_lectura TEXT NOT NULL CHECK (estado_lectura IN ('leido', 'no leido'))
);
