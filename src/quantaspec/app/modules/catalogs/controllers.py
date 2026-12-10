from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from quantaspec.app.modules.users.dependencies import require_admin,require_editor_admin
from quantaspec.app.modules.catalogs.dependencies import ProductServiceDep
from quantaspec.app.modules.catalogs.schemas import (
    Page,
    ProductCreate,
    ProductFilters,
    ProductView,
    ProductUpdate,
)

router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=Page)
async def list_products(
    filters: Annotated[ProductFilters, Query()], service: ProductServiceDep
) -> Page:
    return await service.get_all_products(filters)


@router.get("/{slug}", response_model=ProductView)
async def get_product(slug: str, service: ProductServiceDep) -> ProductView:
    return await service.get_product(slug)


@router.post("", response_model=ProductView,dependencies=[Depends(require_editor_admin)])
async def create_product(
    data: ProductCreate, service: ProductServiceDep
) -> ProductView:
    return await service.create_product(data)


@router.patch("/{slug}", response_model=ProductView,dependencies=[Depends(require_editor_admin)])
async def update_product(
    slug: str, data: ProductUpdate, service: ProductServiceDep
) -> ProductView:
    return await service.update_product(slug, data)


@router.delete("/{slug}", dependencies=[Depends(require_editor_admin)])
async def archive_product(slug: str, service: ProductServiceDep) -> None:
    await service.archive_product(slug)