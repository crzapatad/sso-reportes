CREATE TABLE reportes (
  id SERIAL PRIMARY KEY,
  descripcion TEXT,
  tipo TEXT,
  riesgo TEXT,
  estado TEXT,
  fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);