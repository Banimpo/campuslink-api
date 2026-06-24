from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    age: int
    email: str


class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str

    class Config:
        from_attributes = True

class MessageResponse(BaseModel):
    message: str
