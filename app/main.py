
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.dependencies.database import get_db

from app.routers.product import router as products_router
from app.routers.categories import router as categories_router

app = FastAPI(
    title="casthel confectionery API",
    description="Backend API for the casthel confectionery store",
    version="1.0.0",
)


app.include_router(products_router)
app.include_router(categories_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to casthel confectionery API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "database": "casthel_confectionery",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        )
