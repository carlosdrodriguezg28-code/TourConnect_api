from fastapi import APIRouter, HTTPException
from app.database import database
from app.models.tour_models import (
    categorias, usuarios, destinos, emprendimientos,
    eventos, reseñas, notificaciones, favoritos
)
from app.schemas.tour_schemas import (
    Categoria, UsuarioCreate, UsuarioUpdate, Usuario,
    DestinoCreate, DestinoUpdate, Destino,
    EmprendimientoCreate, Emprendimiento,
    EventoCreate, Evento,
    ReseñaCreate, Reseña,
    NotificacionCreate, Notificacion,
    FavoritoCreate, Favorito, PerfilUsuario
)
from datetime import datetime
from typing import Optional
import math

router = APIRouter(prefix="/tourconnect", tags=["TourConnect"])

# ==========================================
# CATEGORÍAS
# ==========================================
@router.get("/categorias", response_model=list[Categoria])
async def listar_categorias():
    """Lista todas las categorías de turismo disponibles."""
    try:
        query = categorias.select()
        return await database.fetch_all(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener categorías: {str(e)}")

# ==========================================
# USUARIOS
# ==========================================
@router.post("/usuarios", response_model=Usuario)
async def registrar_usuario(usuario: UsuarioCreate):
    """Registra un nuevo turista interno."""
    try:
        query = usuarios.insert().values(
            **usuario.model_dump(),
            activo=True,
            fecha_registro=datetime.utcnow()
        )
        new_id = await database.execute(query)
        
        # Retornar el usuario completo
        usuario_completo = await database.fetch_one(
            usuarios.select().where(usuarios.c.id == new_id)
        )
        return usuario_completo
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al registrar usuario: {str(e)}")

@router.get("/usuarios", response_model=list[Usuario])
async def listar_usuarios():
    """Lista todos los usuarios registrados."""
    try:
        query = usuarios.select()
        return await database.fetch_all(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener usuarios: {str(e)}")

@router.put("/usuarios/{id}", response_model=Usuario)
async def actualizar_usuario(id: int, datos: UsuarioUpdate):
    """Actualiza la información de un usuario."""
    update_data = datos.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No hay datos para actualizar")
    
    try:
        query = usuarios.update().where(usuarios.c.id == id).values(**update_data)
        await database.execute(query)
        
        updated = await database.fetch_one(usuarios.select().where(usuarios.c.id == id))
        if not updated:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return updated
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al actualizar usuario: {str(e)}")

@router.get("/perfil/{usuario_id}", response_model=PerfilUsuario)
async def obtener_perfil_usuario(usuario_id: int):
    """Obtiene el perfil completo del usuario con estadísticas."""
    try:
        usuario = await database.fetch_one(usuarios.select().where(usuarios.c.id == usuario_id))
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        # Estadísticas simuladas
        estadisticas = {
            "destinos_visitados": 12,
            "favoritos_guardados": 8,
            "reseñas_realizadas": 5,
            "eventos_asistidos": 3
        }
        
        return {
            "id": usuario['id'],
            "nombre": usuario['nombre'],
            "apellido": usuario['apellido'],
            "email": usuario['email'],
            "telefono": usuario['telefono'],
            "intereses": usuario['intereses'],
            "estadisticas": estadisticas
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener perfil: {str(e)}")

# ==========================================
# DESTINOS
# ==========================================
@router.post("/destinos", response_model=Destino)
async def crear_destino(destino: DestinoCreate):
    """Crea un nuevo destino turístico."""
    try:
        query = destinos.insert().values(
            **destino.model_dump(),
            activo=True,
            fecha_creacion=datetime.utcnow()
        )
        new_id = await database.execute(query)
        
        destino_completo = await database.fetch_one(
            destinos.select().where(destinos.c.id == new_id)
        )
        return destino_completo
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al crear destino: {str(e)}")

@router.get("/destinos", response_model=list[Destino])
async def listar_destinos(
    categoria_id: Optional[int] = None,
    lat: Optional[float] = None,
    lon: Optional[float] = None,
    radio_km: float = 50.0
):
    """Lista destinos con filtros opcionales."""
    try:
        query = destinos.select().where(destinos.c.activo == True)
        
        if categoria_id:
            query = query.where(destinos.c.categoria_id == categoria_id)
        
        destinos_list = await database.fetch_all(query)
        
        # Filtrar por geolocalización si se proporcionan coordenadas
        if lat and lon:
            destinos_cercanos = []
            for destino in destinos_list:
                distancia = calcular_distancia(lat, lon, destino['ubicacion_lat'], destino['ubicacion_lon'])
                if distancia <= radio_km:
                    destinos_cercanos.append({**dict(destino), "distancia_km": round(distancia, 2)})
            return destinos_cercanos
        
        return destinos_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener destinos: {str(e)}")

@router.get("/destinos/{id}", response_model=Destino)
async def obtener_destino(id: int):
    """Obtiene los detalles completos de un destino."""
    try:
        destino = await database.fetch_one(destinos.select().where(destinos.c.id == id))
        if not destino:
            raise HTTPException(status_code=404, detail="Destino no encontrado")
        
        # Calcular valoración promedio
        reseñas_destino = await database.fetch_all(
            reseñas.select().where(reseñas.c.destino_id == id)
        )
        valoracion_promedio = sum(r['calificacion'] for r in reseñas_destino) / len(reseñas_destino) if reseñas_destino else None
        
        return {**dict(destino), "valoracion_promedio": valoracion_promedio, "total_reseñas": len(reseñas_destino)}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener destino: {str(e)}")

@router.put("/destinos/{id}", response_model=Destino)
async def actualizar_destino(id: int, datos: DestinoUpdate):
    """Actualiza un destino existente."""
    update_data = datos.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No hay datos para actualizar")
    
    try:
        query = destinos.update().where(destinos.c.id == id).values(**update_data)
        await database.execute(query)
        
        updated = await database.fetch_one(destinos.select().where(destinos.c.id == id))
        if not updated:
            raise HTTPException(status_code=404, detail="Destino no encontrado")
        return updated
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al actualizar destino: {str(e)}")

# ==========================================
# EMPRENDIMIENTOS (CORREGIDO)
# ==========================================
@router.post("/emprendimientos", response_model=Emprendimiento)
async def registrar_emprendimiento(emprendimiento: EmprendimientoCreate):
    """Registra un nuevo emprendimiento local."""
    try:
        # Insertar sin transacción explícita (databases la maneja automáticamente)
        query = emprendimientos.insert().values(
            **emprendimiento.model_dump(),
            aprobado=False,
            activo=True,
            fecha_registro=datetime.utcnow()
        )
        new_id = await database.execute(query)
        
        # Retornar el emprendimiento completo
        emprendimiento_completo = await database.fetch_one(
            emprendimientos.select().where(emprendimientos.c.id == new_id)
        )
        return emprendimiento_completo
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al registrar emprendimiento: {str(e)}")

@router.get("/emprendimientos", response_model=list[Emprendimiento])
async def listar_emprendimientos(categoria_id: Optional[int] = None, aprobados: bool = True):
    """Lista emprendimientos locales."""
    try:
        query = emprendimientos.select().where(emprendimientos.c.activo == True)
        if aprobados:
            query = query.where(emprendimientos.c.aprobado == True)
        if categoria_id:
            query = query.where(emprendimientos.c.categoria_id == categoria_id)
        return await database.fetch_all(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener emprendimientos: {str(e)}")

# ==========================================
# EVENTOS
# ==========================================
@router.post("/eventos", response_model=Evento)
async def crear_evento(evento: EventoCreate):
    """Crea un nuevo evento o festival."""
    try:
        query = eventos.insert().values(
            **evento.model_dump(),
            activo=True,
            fecha_creacion=datetime.utcnow()
        )
        new_id = await database.execute(query)
        
        evento_completo = await database.fetch_one(
            eventos.select().where(eventos.c.id == new_id)
        )
        return evento_completo
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al crear evento: {str(e)}")

@router.get("/eventos", response_model=list[Evento])
async def listar_eventos(
    categoria_id: Optional[int] = None,
    proximos: bool = True
):
    """Lista eventos próximos o pasados."""
    try:
        query = eventos.select().where(eventos.c.activo == True)
        
        if proximos:
            query = query.where(eventos.c.fecha_inicio >= datetime.utcnow())
        if categoria_id:
            query = query.where(eventos.c.categoria_id == categoria_id)
        
        query = query.order_by(eventos.c.fecha_inicio.asc())
        return await database.fetch_all(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener eventos: {str(e)}")

# ==========================================
# RESEÑAS
# ==========================================
@router.post("/reseñas", response_model=Reseña)
async def crear_reseña(reseña: ReseñaCreate):
    """Crea una nueva reseña para un destino."""
    try:
        query = reseñas.insert().values(
            **reseña.model_dump(),
            fecha=datetime.utcnow()
        )
        new_id = await database.execute(query)
        
        reseña_completa = await database.fetch_one(
            reseñas.select().where(reseñas.c.id == new_id)
        )
        return reseña_completa
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al crear reseña: {str(e)}")

@router.get("/reseñas/destino/{destino_id}", response_model=list[Reseña])
async def listar_reseñas_destino(destino_id: int):
    """Lista todas las reseñas de un destino."""
    try:
        query = reseñas.select().where(reseñas.c.destino_id == destino_id).order_by(reseñas.c.fecha.desc())
        return await database.fetch_all(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener reseñas: {str(e)}")

# ==========================================
# NOTIFICACIONES
# ==========================================
@router.post("/notificaciones", response_model=Notificacion)
async def crear_notificacion(notificacion: NotificacionCreate):
    """Envía una notificación a un usuario."""
    try:
        query = notificaciones.insert().values(
            **notificacion.model_dump(),
            leida=False,
            fecha_creacion=datetime.utcnow()
        )
        new_id = await database.execute(query)
        
        notificacion_completa = await database.fetch_one(
            notificaciones.select().where(notificaciones.c.id == new_id)
        )
        return notificacion_completa
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al crear notificación: {str(e)}")

@router.get("/notificaciones/usuario/{usuario_id}", response_model=list[Notificacion])
async def listar_notificaciones_usuario(usuario_id: int, no_leidas: bool = False):
    """Lista notificaciones de un usuario."""
    try:
        query = notificaciones.select().where(notificaciones.c.usuario_id == usuario_id)
        if no_leidas:
            query = query.where(notificaciones.c.leida == False)
        query = query.order_by(notificaciones.c.fecha_creacion.desc())
        return await database.fetch_all(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener notificaciones: {str(e)}")

# ==========================================
# FAVORITOS
# ==========================================
@router.post("/favoritos", response_model=Favorito)
async def agregar_favorito(favorito: FavoritoCreate):
    """Agrega un destino a favoritos del usuario."""
    try:
        query = favoritos.insert().values(
            **favorito.model_dump(),
            fecha_agregado=datetime.utcnow()
        )
        new_id = await database.execute(query)
        
        favorito_completo = await database.fetch_one(
            favoritos.select().where(favoritos.c.id == new_id)
        )
        return favorito_completo
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al agregar favorito: {str(e)}")

@router.get("/favoritos/usuario/{usuario_id}", response_model=list[Favorito])
async def listar_favoritos_usuario(usuario_id: int):
    """Lista los destinos favoritos de un usuario."""
    try:
        query = favoritos.select().where(favoritos.c.usuario_id == usuario_id)
        return await database.fetch_all(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener favoritos: {str(e)}")

# ==========================================
# UTILIDADES
# ==========================================
def calcular_distancia(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calcula la distancia en km entre dos puntos geográficos (Fórmula de Haversine)."""
    R = 6371  # Radio de la Tierra en km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c