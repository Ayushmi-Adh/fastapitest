from sqlalchemy import String, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.db.db import Base


class Laptop(Base):
    __tablename__ = "laptops"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    brand: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    model: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    processor: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    ram: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    storage: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    price: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )