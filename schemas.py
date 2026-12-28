from pydantic import BaseModel, Field


class ProductResponse(BaseModel):
    name: str
    price: float
    stock: float


class ProductCreate(BaseModel):
    name: str
    price: float = Field(gt=0)
    stock: float = Field(ge=0)


class ProductPatch(BaseModel):
    name: str | None = None
    price: float | None = Field(default=None, gt=0)
    stock: float | None = Field(default=None, ge=0)


class ProductUpdate(BaseModel):
    name: str
    price: float = Field(gt=0)
    stock: float = Field(ge=0)
