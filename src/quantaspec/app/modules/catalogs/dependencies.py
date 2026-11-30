from typing import Annotated

from fastapi import Depends

from quantaspec.app.db.session import SessionDep
from quantaspec.app.modules.catalogs.repositories import ProductRepository
from quantaspec.app.modules.catalogs.services import ProductService


def get_product_respository(session: SessionDep) -> ProductRepository:
    return ProductRepository(session)


ProductRepositoryDep = Annotated[ProductRepository, Depends(get_product_respository)]



def get_product_service(repo: ProductRepositoryDep) -> ProductService:
    return ProductService(repo)


ProductServiceDep = Annotated[ProductService, Depends(get_product_service)]