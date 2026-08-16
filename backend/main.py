from fastapi import FastAPI
from backend.routes.prediction import router as prediction_router
from backend.routes.history import router as history_router
from backend.routes.auth import router as auth_router

from backend.database import Base
from backend.database import engine

from backend.routes.prediction import (
    router as prediction_router
)

from backend.routes.history import (
    router as history_router
)

# ============================================================
# FIREBASE AUTHENTICATION ROUTES
# ============================================================

from backend.routes.auth import (
    router as auth_router
)


# ============================================================
# CREATE DATABASE TABLES
# ============================================================

Base.metadata.create_all(
    bind=engine
)


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="PCOS Risk Prediction API",

    description=(
        "Machine learning based "
        "PCOS risk screening API"
    ),

    version="1.0.0"
)


# ============================================================
# ROUTES
# ============================================================

app.include_router(
    prediction_router
)

app.include_router(
    history_router
)

# Firebase authentication routes
app.include_router(
    auth_router
)


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():

    return {
        "message": (
            "PCOS Prediction API is running"
        ),
        "status": "success"
    }


# ============================================================
# HEALTH
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }