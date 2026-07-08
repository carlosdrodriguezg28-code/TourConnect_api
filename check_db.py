import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from sqlalchemy import inspect # type: ignore
except ImportError:
    print("❌ Error: No se pudo importar SQLAlchemy. Instálalo con: pip install sqlalchemy")
    sys.exit(1)

try:
    from app.database import engine
except ImportError:
    print("❌ Error: No se pudo importar 'app.database'. Verifica el paquete o la ruta.")
    sys.exit(1)

def _get_inspect():
    return inspect

def verificar_tablas():
    inspect = _get_inspect()
    inspector = inspect(engine)
    tablas = inspector.get_table_names()
    
    print("=" * 60)
    print("🔍 Verificando tablas en la base de datos...")
    print("=" * 60)
    
    if not tablas:
        print("❌ NO HAY TABLAS en la base de datos!")
        print("\n💡 Ejecuta este comando para crear las tablas:")
        print("   python create_tables.py")
        return False
    
    print(f"✅ Se encontraron {len(tablas)} tablas:")
    for tabla in tablas:
        print(f"   • {tabla}")
    
    return True

if __name__ == "__main__":
    verificar_tablas()