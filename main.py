from fastapi import FastAPI

from routers.producto_router import router as producto_router

app = FastAPI()

app.include_router(producto_router)