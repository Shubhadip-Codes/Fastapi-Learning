
from datetime import datetime

from pydantic import BaseModel
from sqlmodel import Field


class CreateUser(BaseModel):
    first_name : str = Field(max_length=50)
    last_name : str = Field(max_length=50)
    username : str = Field(max_length=50)
    email : str = Field(max_length=100)
    password : str = Field(min_length=6)

class UserResponse(BaseModel):
    username : str
    email : str
    password : str = Field(exclude=True)
    first_name: str
    last_name: str
    is_verified : bool = Field(default=False)
    created_at : datetime
    updated_at : datetime 