from app.database import metadata
import datetime
from sqlalchemy import Table, Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Float, JSON

# 1. Catálogo de Categorías de Turismo
categorias = Table(
    "categorias",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("nombre", String(50), nullable=False, unique=True),  # cultural, ecológico, gastronómico, deportivo
    Column("descripcion", Text, nullable=True),
    Column("icono", String(100), nullable=True)  # emoji o icono
)

# 2. Tabla de Usuarios (Turistas Internos)
usuarios = Table(
    "usuarios",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("nombre", String(100), nullable=False),
    Column("apellido", String(100), nullable=False),
    Column("email", String(150), nullable=False, unique=True),
    Column("telefono", String(20), nullable=True),
    Column("ubicacion_lat", Float, nullable=True),
    Column("ubicacion_lon", Float, nullable=True),
    Column("intereses", JSON, nullable=True),  # ["cultural", "ecologico"]
    Column("activo", Boolean, default=True),
    Column("fecha_registro", DateTime, default=datetime.datetime.utcnow)
)

# 3. Tabla de Destinos Turísticos
destinos = Table(
    "destinos",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("nombre", String(200), nullable=False),
    Column("descripcion", Text, nullable=False),
    Column("ubicacion_lat", Float, nullable=False),
    Column("ubicacion_lon", Float, nullable=False),
    Column("categoria_id", Integer, ForeignKey("categorias.id"), nullable=False),
    Column("historia", Text, nullable=True),  # Información cultural/histórica
    Column("ecologia", Text, nullable=True),  # Información ambiental
    Column("horario", String(100), nullable=True),
    Column("entrada_costo", Float, nullable=True),
    Column("imagen_url", String(500), nullable=True),
    Column("activo", Boolean, default=True),
    Column("fecha_creacion", DateTime, default=datetime.datetime.utcnow)
)

# 4. Tabla de Emprendimientos Locales
emprendimientos = Table(
    "emprendimientos",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("nombre", String(200), nullable=False),
    Column("descripcion", Text, nullable=False),
    Column("categoria_id", Integer, ForeignKey("categorias.id"), nullable=False),
    Column("ubicacion_lat", Float, nullable=False),
    Column("ubicacion_lon", Float, nullable=False),
    Column("contacto", String(100), nullable=True),
    Column("telefono", String(20), nullable=True),
    Column("horario", String(100), nullable=True),
    Column("imagen_url", String(500), nullable=True),
    Column("aprobado", Boolean, default=False),  # Requiere aprobación admin
    Column("activo", Boolean, default=True),
    Column("fecha_registro", DateTime, default=datetime.datetime.utcnow)
)

# 5. Tabla de Eventos y Festivales
eventos = Table(
    "eventos",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("nombre", String(200), nullable=False),
    Column("descripcion", Text, nullable=False),
    Column("categoria_id", Integer, ForeignKey("categorias.id"), nullable=False),
    Column("ubicacion_lat", Float, nullable=False),
    Column("ubicacion_lon", Float, nullable=False),
    Column("fecha_inicio", DateTime, nullable=False),
    Column("fecha_fin", DateTime, nullable=True),
    Column("costo_entrada", Float, nullable=True),
    Column("organizador", String(200), nullable=True),
    Column("imagen_url", String(500), nullable=True),
    Column("activo", Boolean, default=True),
    Column("fecha_creacion", DateTime, default=datetime.datetime.utcnow)
)

# 6. Tabla de Reseñas y Calificaciones
reseñas = Table(
    "reseñas",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("usuario_id", Integer, ForeignKey("usuarios.id"), nullable=False),
    Column("destino_id", Integer, ForeignKey("destinos.id"), nullable=False),
    Column("calificacion", Integer, nullable=False),  # 1-5 estrellas
    Column("comentario", Text, nullable=True),
    Column("fecha", DateTime, default=datetime.datetime.utcnow)
)

# 7. Tabla de Notificaciones
notificaciones = Table(
    "notificaciones",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("usuario_id", Integer, ForeignKey("usuarios.id"), nullable=False),
    Column("titulo", String(200), nullable=False),
    Column("mensaje", Text, nullable=False),
    Column("tipo", String(50), nullable=False),  # evento, recomendacion, promocion
    Column("leida", Boolean, default=False),
    Column("fecha_creacion", DateTime, default=datetime.datetime.utcnow)
)

# 8. Tabla de Favoritos
favoritos = Table(
    "favoritos",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("usuario_id", Integer, ForeignKey("usuarios.id"), nullable=False),
    Column("destino_id", Integer, ForeignKey("destinos.id"), nullable=False),
    Column("fecha_agregado", DateTime, default=datetime.datetime.utcnow)
)