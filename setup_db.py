"""
 TourConnect - Script de Configuración Automática
Crea las tablas y carga datos de prueba para desarrollo.
Ejecutar: python setup_db.py
"""
import sys
import os
from datetime import datetime

# Agregar raíz del proyecto al path para imports relativos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import engine, metadata
from app.models.tour_models import (
    categorias, usuarios, destinos, emprendimientos, eventos
)

def crear_tablas():
    """Crea todas las tablas definidas en tour_models.py"""
    print("🔧 Creando/verificando tablas...")
    metadata.create_all(engine)
    print("✅ Tablas listas en la base de datos.")

def cargar_datos_prueba():
    """Inserta datos iniciales para probar la API"""
    print("🌱 Cargando datos de prueba...")
    
    with engine.connect() as conn:
        # 1️⃣ Categorías
        conn.execute(categorias.insert(), [
            {"nombre": "Cultural", "descripcion": "Sitios históricos y patrimonio", "icono": "🏛️"},
            {"nombre": "Ecológico", "descripcion": "Naturaleza, parques y biodiversidad", "icono": "🌿"},
            {"nombre": "Gastronómico", "descripcion": "Sabores locales y tradiciones culinarias", "icono": "🍽️"},
            {"nombre": "Deportivo", "descripcion": "Aventura, surf y actividades físicas", "icono": "⚽"}
        ])
        print("   ✅ 4 Categorías insertadas")

        # 2️⃣ Usuarios
        conn.execute(usuarios.insert(), [
            {
                "nombre": "Carlos", "apellido": "Rodríguez", "email": "carlos@email.com",
                "telefono": "+507 6000-0001", "ubicacion_lat": 8.9824, "ubicacion_lon": -79.5199,
                "intereses": ["cultural", "ecologico"], "activo": True
            },
            {
                "nombre": "María", "apellido": "González", "email": "maria@email.com",
                "telefono": "+507 6000-0002", "ubicacion_lat": 8.9846, "ubicacion_lon": -79.5192,
                "intereses": ["gastronomico"], "activo": True
            }
        ])
        print("   ✅ 2 Usuarios insertados")

        # 3️⃣ Destinos
        conn.execute(destinos.insert(), [
            {
                "nombre": "Casco Antiguo", "descripcion": "Centro histórico colonial de Panamá",
                "ubicacion_lat": 8.9540, "ubicacion_lon": -79.5359, "categoria_id": 1,
                "historia": "Fundado en 1673 tras la destrucción de Panamá Viejo",
                "horario": "24/7", "entrada_costo": 0.0, "activo": True
            },
            {
                "nombre": "Parque Nacional Soberanía", "descripcion": "Biodiversidad y senderismo tropical",
                "ubicacion_lat": 9.1234, "ubicacion_lon": -79.7000, "categoria_id": 2,
                "historia": "Protege la cuenca hidrográfica del Canal de Panamá",
                "horario": "7:00 AM - 5:00 PM", "entrada_costo": 5.0, "activo": True
            },
            {
                "nombre": "Isla Taboga", "descripcion": "La Isla de las Flores",
                "ubicacion_lat": 8.8333, "ubicacion_lon": -79.5333, "categoria_id": 1,
                "historia": "Alberga la iglesia más antigua de la costa pacífica americana",
                "horario": "Ferry: 8:00 AM - 4:00 PM", "entrada_costo": 25.0, "activo": True
            }
        ])
        print("   ✅ 3 Destinos insertados")

        # 4️⃣ Emprendimientos
        conn.execute(emprendimientos.insert(), [
            {
                "nombre": "Restaurante El Fogón", "descripcion": "Comida típica panameña y ambiente familiar",
                "categoria_id": 3, "ubicacion_lat": 8.9800, "ubicacion_lon": -79.5200,
                "contacto": "fogon@email.com", "telefono": "+507 6000-0003",
                "horario": "8:00 AM - 10:00 PM", "activo": True, "aprobado": True
            },
            {
                "nombre": "Artesanías Emberá", "descripcion": "Piezas únicas de la cultura originaria",
                "categoria_id": 1, "ubicacion_lat": 9.0500, "ubicacion_lon": -79.6000,
                "contacto": "artesanias@email.com", "telefono": "+507 6000-0004",
                "horario": "9:00 AM - 6:00 PM", "activo": True, "aprobado": False
            }
        ])
        print("   ✅ 2 Emprendimientos insertados")

        # 5️⃣ Eventos
        conn.execute(eventos.insert(), [
            {
                "nombre": "Festival de la Mejorana", "descripcion": "Celebración de música y danza tradicional",
                "categoria_id": 1, "ubicacion_lat": 7.9742, "ubicacion_lon": -80.4047,
                "fecha_inicio": datetime(2026, 7, 15, 10, 0),
                "fecha_fin": datetime(2026, 7, 20, 22, 0),
                "costo_entrada": 15.0, "organizador": "Ministerio de Cultura",
                "activo": True
            }
        ])
        print("   ✅ 1 Evento insertado")

        # ️ IMPORTANTE: Confirmar transacción
        conn.commit()
    
    print(" ¡Base de datos cargada exitosamente!")

if __name__ == "__main__":
    print("="*50)
    print(" TourConnect Panamá - Configuración Automática")
    print("="*50)
    try:
        crear_tablas()
        cargar_datos_prueba()
    except Exception as e:
        print(f"\n❌ Error durante la configuración: {e}")
        print("\n💡 Posibles soluciones:")
        print("   1. Verifica que PostgreSQL esté corriendo")
        print("   2. Revisa las credenciales en .env")
        print("   3. Asegúrate de tener psycopg2 instalado: pip install psycopg2-binary")