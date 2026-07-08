from contextlib import asynccontextmanager
from fastapi import FastAPI # type: ignore
from fastapi.middleware.cors import CORSMiddleware # type: ignore
from fastapi.responses import HTMLResponse # type: ignore
from fastapi.staticfiles import StaticFiles # type: ignore
from app.database import database
from app.routers import tour_routers

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Conectar a la base de datos al iniciar la aplicación
    await database.connect()
    yield
    # Desconectar de la base de datos al cerrar la aplicación
    await database.disconnect()

app = FastAPI(lifespan=lifespan, title="TourConnect Panamá API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

# Registro del router de TourConnect
app.include_router(tour_routers.router, prefix="/api")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>TourConnect Panamá</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f0f8ff; }
            .container { max-width: 800px; margin: 0 auto; text-align: center; }
            h1 { color: #0066cc; }
            .logo { height: 60px; width: auto; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1> TourConnect Panamá</h1>
            <p>Red Inteligente de Turismo Interno</p>
            <p>Sistema en desarrollo - Universidad Tecnológica de Panamá</p>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)