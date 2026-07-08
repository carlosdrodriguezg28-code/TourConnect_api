"""
Script para probar que la API de TourConnect funcione correctamente.
Ejecutar: python test_api.py
"""
try:
    import requests # type: ignore
except ImportError:
    print("❌ Error: 'requests' no está instalado")
    print("   Instálalo con: pip install requests")
    exit(1)
import json

BASE_URL = "http://127.0.0.1:8000/api/tourconnect"

def test_categorias():
    print("\n" + "="*60)
    print("🧪 TEST 1: Listar Categorías")
    print("="*60)
    try:
        response = requests.get(f"{BASE_URL}/categorias")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            categorias = response.json()
            print(f"✅ Encontradas {len(categorias)} categorías")
            for cat in categorias:
                print(f"   • {cat['nombre']}")
        else:
            print(f"❌ Error: {response.text}")
    except Exception as e:
        print(f"❌ Error de conexión: {str(e)}")

def test_crear_emprendimiento():
    print("\n" + "="*60)
    print("🧪 TEST 2: Registrar Emprendimiento")
    print("="*60)
    
    emprendimiento_data = {
        "nombre": "Restaurante Test",
        "descripcion": "Comida típica panameña",
        "categoria_id": 1,
        "ubicacion_lat": 8.9824,
        "ubicacion_lon": -79.5199,
        "contacto": "test@email.com",
        "telefono": "+507 6000-0000",
        "horario": "8:00 AM - 10:00 PM",
        "imagen_url": "https://example.com/test.jpg"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/emprendimientos", json=emprendimiento_data)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Emprendimiento creado con ID: {data['id']}")
            print(f"   Nombre: {data['nombre']}")
            print(f"   Aprobado: {data['aprobado']}")
            print(f"   Activo: {data['activo']}")
        else:
            print(f"❌ Error: {response.text}")
    except Exception as e:
        print(f"❌ Error de conexión: {str(e)}")

def test_listar_emprendimientos():
    print("\n" + "="*60)
    print("🧪 TEST 3: Listar Emprendimientos")
    print("="*60)
    try:
        response = requests.get(f"{BASE_URL}/emprendimientos?aprobados=false")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            emprendimientos = response.json()
            print(f"✅ Encontrados {len(emprendimientos)} emprendimientos")
            for emp in emprendimientos:
                print(f"   • {emp['nombre']} (Aprobado: {emp['aprobado']})")
        else:
            print(f"❌ Error: {response.text}")
    except Exception as e:
        print(f"❌ Error de conexión: {str(e)}")

if __name__ == "__main__":
    print("🌴 TourConnect - Prueba de API")
    print("="*60)
    
    # Asegúrate de que el servidor esté corriendo
    print("\n⚠️  Asegúrate de que el servidor esté corriendo:")
    print("   uvicorn app.main:app --reload")
    input("\nPresiona Enter para continuar...")
    
    test_categorias()
    test_crear_emprendimiento()
    test_listar_emprendimientos()
    
    print("\n" + "="*60)
    print("✅ Pruebas completadas")
    print("="*60)