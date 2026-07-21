from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):

    name: str = Field(..., min_length=2, max_length=100)

    email: EmailStr


class UserCreate(UserBase):

    password: str = Field(..., min_length=8)

    role: str = "employee"


class UserResponse(UserBase):

    id: int

    role: str

    model_config = {
        "from_attributes": True
    }