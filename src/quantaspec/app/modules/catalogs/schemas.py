import uuid
from decimal import Decimal
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, computed_field

from quantaspec.app.modules.catalogs.models import Category


class ProductBase(BaseModel):
    name:str = Field(min_length=2,max_length=255)
    brand:str = Field(min_length=2,max_length=255)
    category: Category
    stock: int = Field(ge=0)
    warranty_months: int = Field(ge=0,default=12)
    price:Decimal = Field(gt=0,max_digits=10,decimal_places=2)
    description: str = ""
    specs: dict[str,Any] = {}

class ProductCreate(ProductBase):
    slug:str = Field(min_length=2,max_length=255)

class ProductView(ProductBase):
    id: uuid.UUID
    slug: str
    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def in_stock(self) -> bool:
        return self.stock > 0

class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2,max_length=255)
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    stock: int | None = Field(default=None, ge=0)
    description: str | None = None
    warranty_months: int | None = Field(default=None, ge=0)
    specs: dict[str, Any] | None = None


class SortOption(str,Enum):
    NEWEST = "newest"
    PRICE_ASC = "price_asc"
    PRICE_DESC = "price_desc"
    NAME = "name"

class ProductFilters(BaseModel):
    q: str | None = Field(default=None, min_length=2, max_length=100)
    category: Category | None = None
    brand: str | None = None
    min_price: Decimal | None = Field(default=None, gt=0)
    max_price: Decimal | None = Field(default=None, gt=0)
    in_stock: bool | None = None
    sort: SortOption = SortOption.NEWEST
    page: int = 1
    page_size: int = 10

class Page(BaseModel):
    items: list[ProductView]
    total: int
    page: int
    page_size: int