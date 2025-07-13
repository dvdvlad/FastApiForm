from pydantic import BaseModel, ConfigDict
from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped
from db.base import Base
from fastapi import APIRouter
router=APIRouter(prefix="/post")

class PostShems(BaseModel):
    tittle:str
    content:str

class PostModels(Base):
    __tablename__="Posts"
    tittle:Mapped[str]=mapped_column(String(48))
    content:Mapped[str]=mapped_column()
