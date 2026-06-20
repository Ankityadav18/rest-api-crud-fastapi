from pydantic import BaseModel, Field
from typing import Optional


class User(BaseModel):
    id: int
    name: str = Field(..., min_length=1, description="Full name of the user")
    email: str = Field(..., description="Email address of the user")
    age: Optional[int] = Field(None, ge=0, le=150, description="Age of the user")


class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, description="Full name of the user")
    email: str = Field(..., description="Email address of the user")
    age: Optional[int] = Field(None, ge=0, le=150, description="Age of the user")