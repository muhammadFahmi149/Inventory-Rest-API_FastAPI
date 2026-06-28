from fastapi import FastAPI

from app.core.database import Base, engine

from app.api.category import router as category_router
from app.api.supplier import router as supplier_router
from app.api.item import router as item_router
from app.api import health

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventory Management REST API",
    version="1.0.0",
    description="Mini Project - Cloud Computing"
)

app.include_router(category_router)
app.include_router(supplier_router)
app.include_router(item_router)
app.include_router(health.router)

@app.get("/")
def root():
    return {
        "message": "Inventory Management REST API sedang berjalan."
    }