from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str

    class Config:
        from_attributes = True  # previously orm_mode = True

class UserResponse(UserCreate):
    id: int
