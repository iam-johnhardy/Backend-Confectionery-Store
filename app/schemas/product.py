
from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal


# Data required when creating a product
class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    image_url: str | None = Field(default=None, max_length=500)
    stock_quantity: int = Field(default=0, ge=0)
    is_available: bool = True
    category_id: int = Field(gt=0)


# Data accepted when updating a product
class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    description: str | None = None
    price: Decimal | None = Field(
        default=None, gt=0, max_digits=10, decimal_places=2
    )
    image_url: str | None = Field(default=None, max_length=500)
    stock_quantity: int | None = Field(default=None, ge=0)
    is_available: bool | None = None
    category_id: int | None = Field(default=None, gt=0)


# Data returned by the API
class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None
    price: Decimal
    image_url: str | None
    stock_quantity: int
    is_available: bool
    category_id: int

    model_config = ConfigDict(from_attributes=True)

# Now Pydantic understands that:
# - items contains a list of products.
# - Each product must follow ProductResponse.
# - pagination contains pagination metadata.
class PaginationInfo(BaseModel):
    total_items: int
    total_pages: int
    current_page: int
    page_size: int
    has_next: bool
    has_previous: bool


class ProductListResponse(BaseModel):
    items: list[ProductResponse]
    pagination: PaginationInfo

