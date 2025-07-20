from pydantic import BaseModel
from typing import List
from sqlalchemy.orm import Mapped, relationship
from db.base import Base
from post.post import PostModels
class UserShem(BaseModel):
    name:str
    password:str

class UserModel(Base):
    __tablename__="Users"
    name:Mapped[str]
    password:Mapped[str]
    posts: Mapped[List["PostModels"]] = relationship(back_populates="owner")
