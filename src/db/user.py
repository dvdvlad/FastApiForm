from pydantic import BaseModel
from sqlalchemy.orm import Mapped
from .base import Base
class User(BaseModel):
    name:str
    password:str

class UserModel(Base):
    __tablename__="Users"
    name:Mapped[str]
    password:Mapped[str]
