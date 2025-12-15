from pydantic import BaseModel, EmailStr
from typing import List, Optional

# --------------------
# Post Schemas
# --------------------

class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    author_id: int

class PostResponse(PostBase):
    id: int
    author_id: int

    class Config:
        from_attributes = True


# --------------------
# Author Schemas
# --------------------

class AuthorBase(BaseModel):
    name: str
    email: EmailStr

class AuthorCreate(AuthorBase):
    pass

class AuthorResponse(AuthorBase):
    id: int

    class Config:
        from_attributes = True


# --------------------
# Nested Response
# --------------------

class AuthorWithPosts(AuthorResponse):
    posts: List[PostResponse] = []
