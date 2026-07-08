"""
Script para crear todas las tablas de TourConnect en la base de datos.
Ejecutar una sola vez: python create_tables.py
"""
import sys
import os

# Agregar la ruta del proyecto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import engine, metadata

# IMPORTAR TODOS LOS MODELOS para que se registren en el metadata
from app.models.tour_models import (
    categorias, usuarios, destinos, emprendimientos,
    eventos, reseñas, notificaciones, favoritos
)

def crear_tablas():
    """Crea todas las tablas definidas en los modelos."""
    print("=" * 60)
    print("🌴 TourConnect - Creación de Base de Datos")
    print("=" * 60)
    
    try:
        # Crear todas las tablas
        metadata.create_all(engine)
        
        print("✅ ¡Tablas creadas exitosamente!")
        print("\n📋 Tablas creadas:")
        print("   • categorias")
        print("   • usuarios")
        print("   • destinos")
        print("   • emprendimientos")
        print("   • eventos")
        print("   • reseñas")
        print("   • notificaciones")
        print("   • favoritos")
        print("\n" + "=" * 60)
        print("🎉 ¡Base de datos lista para usar!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error al crear las tablas: {str(e)}")
        print("\n💡 Posibles soluciones:")
        print("   1. Verifica que PostgreSQL esté corriendo")
        print("   2. Verifica las credenciales en el archivo .env")
        print("   3. Asegúrate de que la base de datos 'tourconnect_db' exista")
        print("   4. Instala psycopg2: pip install psycopg2-binary")

if __name__ == "__main__":
    crear_tablas()