from pydantic import BaseModel, ConfigDict, TypeAdapter


class Product(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: int
    title: str
    description: str
    category: str
    price: float
    rating: float
    stock: int


class ProductList(BaseModel):
    model_config = ConfigDict(extra="allow")

    products: list[Product]
    total: int
    skip: int
    limit: int


class DeletedProduct(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: int
    isDeleted: bool
    deletedOn: str


class ProductMutation(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: int
    title: str | None = None
    price: float | None = None
    category: str | None = None


categories_adapter = TypeAdapter(list[str])
