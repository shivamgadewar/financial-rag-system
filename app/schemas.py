from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UserRegister(BaseModel):

    username: str
    email: str
    password: str


class UserLogin(BaseModel):

    email: str
    password: str


class TokenResponse(BaseModel):

    access_token: str
    token_type: str = "bearer"




class RoleCreate(BaseModel):

    role_name: str


class AssignRole(BaseModel):

    user_id: int
    role_id: int




class DocumentResponse(BaseModel):

    id: int
    title: str
    company_name: str
    document_type: str
    uploaded_by: int
    created_at: datetime

    class Config:
        orm_mode = True




class SearchQuery(BaseModel):

    query: str


class SearchResponse(BaseModel):

    content: str
    score: Optional[float]