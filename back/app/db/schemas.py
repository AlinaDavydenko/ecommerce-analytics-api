from pydantic import BaseModel, EmailStr
from datetime import datetime


# SCHEMAS FOR PRODUCT

class ProductCreate(BaseModel):
    name: str
    category_id: int
    description: str | None = None
    price: int

class ProductRead(BaseModel):
    id: int 
    name: str
    category_id: int
    description: str | None = None
    price: int
    created_at: datetime

    class Config: 
        from_attributes = True


# SCHEMAS FOR USERS (CASTOMERS)

class UserCreate(BaseModel):
    email: EmailStr
    username: str

class UserRead(BaseModel):
    id: int
    email: EmailStr
    username: str
    created_at: datetime

    class Config:
        from_attributes = True


# SCHEMAS FOR CATEGORIES

class CategoryCreate(BaseModel):
    name: str 
    description: str | None = None

class CategoryRead(BaseModel):
    id: int 
    name: str 
    description: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True
