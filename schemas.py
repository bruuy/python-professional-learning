from pydantic import BaseModel, Field


class ProductResponse(BaseModel):
    name: str
    price: int
    stock: int


class ProductCreate(BaseModel):
    name: str
    price: int = Field(gt=0)
    stock: int = Field(ge=0)


class ProductPatch(BaseModel):
    name: str | None = None
    price: int | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)


class ProductUpdate(BaseModel):
    name: str
    price: int = Field(gt=0)
    stock: int = Field(ge=0)
