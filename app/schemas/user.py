# from pydantic import BaseModel, EmailStr, Field, validator
# from datetime import datetime
# from typing import Optional
# from enum import Enum
# import re

# class Gender(str, Enum):
#     M = "M"
#     F = "F"

# class UserCategory(str, Enum):
#     buyer = "buyer"
#     seller = "seller"

# class UserCreate(BaseModel):
#     name: str = Field(..., min_length=2, max_length=100)
#     email: EmailStr
#     phone: str = Field(..., min_length=10, max_length=20)
#     gender: Gender
#     category: UserCategory
#     location: str = Field(..., min_length=3, max_length=255)

#     @validator('password')
#     def validate_password_strength(cls, v):
#         if len(v) < 6:
#             raise ValueError('Password must be at least 6 characters long')
#         if not re.search(r'[A-Z]', v):
#             raise ValueError('Password must contain at least one uppercase letter')
#         if not re.search(r'[a-z]', v):
#             raise ValueError('Password must contain at least one lowercase letter')
#         if not re.search(r'\d', v):
#             raise ValueError('Password must contain at least one number')
#         if not re.search(r'[!@#$%^&*(),.?":{}|<>]', v):
#             raise ValueError('Password must contain at least one special character')
#         return v
    
#     @validator("phone")
#     def validate_phone(cls, v):
#         cleaned = "".join(filter(str.isdigit, v))
#         if v.startswith("+"):
#             if not v.startswith("+234"):
#                 raise ValueError("International numbers must start with +234")
#             if len(cleaned) != 13: 
#                 raise ValueError("Phone number must have 10 digits after +234")
#         else:
#             if not (v.startswith("0") and len(cleaned) == 11 or len(cleaned) == 10):
#                 raise ValueError("Nigerian number must be 11 digits (e.g. 08012345678)")
#             if not cleaned.startswith(("070", "080", "081", "090", "091")):
#                 raise ValueError("Invalid Nigerian mobile prefix")

#         return v.strip()

# class UserCreate(UserBase):
#     password: str = Field(..., min_length=8)


# class UserUpdate(BaseModel):
#     name: Optional[str] = None
#     phone: Optional[str] = None
#     location: Optional[str] = None


# class UserResponse(UserBase):
#     id: int
#     created_at: datetime
#     updated_at: Optional[datetime] = None

#     class Config:
#         from_attributes = True
        

# class UserInDb(UserCreate):
#     create_at: datetime
#     update_at: datetime

# app/schemas/user.py
from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime
from typing import Optional
from enum import Enum


class Gender(str, Enum):
    M = "M"
    F = "F"


class UserCategory(str, Enum):
    buyer = "buyer"
    farmer = "farmer"


class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=20)
    gender: Gender
    category: UserCategory
    location: str = Field(..., min_length=3, max_length=255)

    @field_validator("email")
    @classmethod
    def email_lowercase(cls, v: str) -> str:
        return v.lower()

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        cleaned = "".join(filter(str.isdigit, v))
        if v.startswith("+234"):
            if len(cleaned) != 13:
                raise ValueError("Phone must be +234 followed by 10 digits")
        elif v.startswith("0"):
            if len(cleaned) != 11:
                raise ValueError("Local number must be 11 digits (e.g. 08012345678)")
        else:
            raise ValueError("Phone must start with +234 or 0")
        return v.strip()


class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

    # Optional: strong password rule (you can remove if you don’t want it)
    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        return v


class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None


class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True