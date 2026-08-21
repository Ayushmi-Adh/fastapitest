from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.db.db import get_db
from app.models.laptop import Laptop


router = APIRouter(
    prefix="/api/laptop",
    tags=["Laptop"],
)


class LaptopCreate(BaseModel):
    brand: str
    model: str
    processor: str
    ram: int
    storage: int
    price: float


class LaptopUpdate(BaseModel):
    brand: str
    model: str
    processor: str
    ram: int
    storage: int
    price: float


@router.get("/")
def get_laptops(db: Session = Depends(get_db)):
    laptops = db.query(Laptop).all()

    return laptops


@router.post("/")
def create_laptop(
    laptop: LaptopCreate,
    db: Session = Depends(get_db),
):
    new_laptop = Laptop(
        brand=laptop.brand,
        model=laptop.model,
        processor=laptop.processor,
        ram=laptop.ram,
        storage=laptop.storage,
        price=laptop.price,
    )

    db.add(new_laptop)
    db.commit()
    db.refresh(new_laptop)

    return new_laptop


@router.put("/{laptop_id}")
def update_laptop(
    laptop_id: int,
    laptop: LaptopUpdate,
    db: Session = Depends(get_db),
):
    existing_laptop = (
        db.query(Laptop)
        .filter(Laptop.id == laptop_id)
        .first()
    )

    if existing_laptop is None:
        raise HTTPException(
            status_code=404,
            detail="Laptop not found",
        )

    existing_laptop.brand = laptop.brand
    existing_laptop.model = laptop.model
    existing_laptop.processor = laptop.processor
    existing_laptop.ram = laptop.ram
    existing_laptop.storage = laptop.storage
    existing_laptop.price = laptop.price

    db.commit()
    db.refresh(existing_laptop)

    return existing_laptop