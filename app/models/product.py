from sqlalchemy import String, Text, ForeignKey, Numeric, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(150), nullable=False
    )

    description: Mapped[str | None] = mapped_column(Text)

    price: Mapped[float] = mapped_column(
        Numeric(10, 2), nullable=False
    )

    image_url: Mapped[str | None] = mapped_column(String(500))

    stock_quantity: Mapped[int] = mapped_column(
        Integer, default=0
    )

    is_available: Mapped[bool] = mapped_column(
        Boolean, default=True
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"), nullable=False
    )

    category = relationship(
        "Category",
        back_populates="products"
    )