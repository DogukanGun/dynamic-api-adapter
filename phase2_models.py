"""Auto-generated Pydantic models."""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime



# Models for /users



class UsersResponse(BaseModel):
    """Response model for GET /users."""

    id: int

    name: str

    email: str

    active: bool


    class Config:
        from_attributes = True




# Models for /products



class ProductsResponse(BaseModel):
    """Response model for GET /products."""

    id: int

    title: str

    price: float

    stock: int


    class Config:
        from_attributes = True



