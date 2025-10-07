from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from pydantic.types import conint


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class PostBase(BaseModel):
    title: str
    content: str 
    published:bool = True


class PostCreate(PostBase):
    pass
    

class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserOut
    # vote: int

    class Config:
        from_attributes = True

# class PostOut(PostBase):
#     Post: Post
#     vote: int

#     class Config:
#         from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: Optional[int] = None


class Vote(BaseModel):
    post_id: int
    dir: conint(le=1)
    
    
# class PostWithVotes(PostBase):
#     id: int
#     created_at: datetime
#     owner_id: int
#     owner: UserOut
#     votes: int  # Add votes directly to the post
    
#     class Config:
#         from_attributes = True


# In schemas.py
class PostWithVotes(PostBase):  # Or whatever your base post schema is
    id: int
    title: str
    content: str
    created_at: datetime
    owner_id: int
    owner: UserOut  # Adjust based on your User schema
    votes: int
    
    class Config:
        from_attributes = True