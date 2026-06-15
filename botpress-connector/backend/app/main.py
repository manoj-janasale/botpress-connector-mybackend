from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routes.health import router as health_router
from app.routes.resources import router as resource_router
from app.routes.validation import (
    router as validation_router,
)
from app.routes.scans import (
    router as scan_router,
)

# Create SQLite tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Botpress Connector API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(resource_router)
app.include_router(validation_router)
app.include_router(scan_router)


@app.get("/")
def root():
    return {
        "message": "Botpress Connector API",
        "docs": "/docs",
    }