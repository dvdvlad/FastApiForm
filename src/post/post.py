from pydantic import BaseModel
from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy.schema import ForeignKey
from db.base import Base
from fastapi import APIRouter

router=APIRouter(prefix="/post")

class PostShems(BaseModel):
    tittle:str
    content:str
    ownerID:int

class PostModels(Base):
    __tablename__="Posts"
    tittle:Mapped[str] =mapped_column(String(48))
    content:Mapped[str] =mapped_column()
    ownerID:Mapped[int] = mapped_column(ForeignKey("Users.id"))
    owner:Mapped["UserModel"] = relationship(back_populates="posts")
