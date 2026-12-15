from fastapi import FastAPI
from fastapi.responses import JSONResponse
from exceptions import NotFoundError, ValidationError, ConflictError

from routers.producto_router import router as producto_router
from routers.lote_router     import router as lote_router

app = FastAPI()

app.include_router(producto_router)
app.include_router(lote_router)

@app.exception_handler(NotFoundError)
def not_found_handler(request, exc):

    return JSONResponse(
        status_code= 404,
        content= {"detail" : str(exc)}
    )

@app.exception_handler(ValidationError)
def validation_handler(request, exc):

    return JSONResponse(
        status_code= 400,
        content= {"detail" : str(exc)}
    )

@app.exception_handler(ConflictError)
def conflict_handler(request, exc):

    return JSONResponse(
        status_code= 409,
        content= {"detail" : str(exc)}
    )