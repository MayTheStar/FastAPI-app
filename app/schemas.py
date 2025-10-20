from pydantic import BaseModel, Field, EmailStr
from typing import Optional

# --- Users ---
class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=50)

class UserOut(UserBase):
    id: int

# --- Items ---
class ItemBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None

class ItemCreate(ItemBase):
    pass

class ItemUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=2, max_length=100)
    description: Optional[str] = None

class ItemOut(ItemBase):
    id: int
    owner_id: int

# --- Auth ---
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class Login(BaseModel):
    email: EmailStr
    password: str