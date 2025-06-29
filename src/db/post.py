from pydantic import BaseModel
from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped
from .base import Base

class PostShems(BaseModel):
    tittle:str
    content:str

class PostModels(Base):
    __tablename__="Posts"
    tittle:Mapped[str]=mapped_column(String(48))
    content:Mapped[str]=mapped_column()
