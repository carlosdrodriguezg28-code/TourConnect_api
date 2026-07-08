from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

# --- Categorías ---
class CategoriaBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    icono: Optional[str] = None

class Categoria(CategoriaBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# --- Usuarios ---
class UsuarioCreate(BaseModel):
    nombre: str
    apellido: str
    email: EmailStr
    telefono: Optional[str] = None
    ubicacion_lat: Optional[float] = None
    ubicacion_lon: Optional[float] = None
    intereses: Optional[List[str]] = None

class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    telefono: Optional[str] = None
    ubicacion_lat: Optional[float] = None
    ubicacion_lon: Optional[float] = None
    intereses: Optional[List[str]] = None

class Usuario(UsuarioCreate):
    id: int
    activo: bool
    fecha_registro: datetime
    model_config = ConfigDict(from_attributes=True)

# --- Destinos ---
class DestinoCreate(BaseModel):
    nombre: str
    descripcion: str
    ubicacion_lat: float
    ubicacion_lon: float
    categoria_id: int
    historia: Optional[str] = None
    ecologia: Optional[str] = None
    horario: Optional[str] = None
    entrada_costo: Optional[float] = None
    imagen_url: Optional[str] = None

class DestinoUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    historia: Optional[str] = None
    ecologia: Optional[str] = None
    horario: Optional[str] = None
    entrada_costo: Optional[float] = None
    imagen_url: Optional[str] = None
    activo: Optional[bool] = None

class Destino(DestinoCreate):
    id: int
    activo: bool
    fecha_creacion: datetime
    valoracion_promedio: Optional[float] = None
    total_reseñas: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

# --- Emprendimientos ---
class EmprendimientoCreate(BaseModel):
    nombre: str
    descripcion: str
    categoria_id: int
    ubicacion_lat: float
    ubicacion_lon: float
    contacto: Optional[str] = None
    telefono: Optional[str] = None
    horario: Optional[str] = None
    imagen_url: Optional[str] = None

class Emprendimiento(EmprendimientoCreate):
    id: int
    aprobado: bool
    activo: bool
    fecha_registro: datetime
    model_config = ConfigDict(from_attributes=True)

# --- Eventos ---
class EventoCreate(BaseModel):
    nombre: str
    descripcion: str
    categoria_id: int
    ubicacion_lat: float
    ubicacion_lon: float
    fecha_inicio: datetime
    fecha_fin: Optional[datetime] = None
    costo_entrada: Optional[float] = None
    organizador: Optional[str] = None
    imagen_url: Optional[str] = None

class Evento(EventoCreate):
    id: int
    activo: bool
    fecha_creacion: datetime
    model_config = ConfigDict(from_attributes=True)

# --- Reseñas ---
class ReseñaCreate(BaseModel):
    usuario_id: int
    destino_id: int
    calificacion: int = Field(..., ge=1, le=5)
    comentario: Optional[str] = None

class Reseña(ReseñaCreate):
    id: int
    fecha: datetime
    model_config = ConfigDict(from_attributes=True)

# --- Notificaciones ---
class NotificacionCreate(BaseModel):
    usuario_id: int
    titulo: str
    mensaje: str
    tipo: str  # evento, recomendacion, promocion

class Notificacion(NotificacionCreate):
    id: int
    leida: bool
    fecha_creacion: datetime
    model_config = ConfigDict(from_attributes=True)

# --- Favoritos ---
class FavoritoCreate(BaseModel):
    usuario_id: int
    destino_id: int

class Favorito(FavoritoCreate):
    id: int
    fecha_agregado: datetime
    model_config = ConfigDict(from_attributes=True)

# --- Perfil de Usuario ---
class PerfilUsuario(BaseModel):
    id: int
    nombre: str
    apellido: str
    email: str
    telefono: Optional[str] = None
    intereses: Optional[List[str]] = None
    estadisticas: Dict[str, Any]  # destinos_visitados, favoritos, reseñas
    model_config = ConfigDict(from_attributes=True)