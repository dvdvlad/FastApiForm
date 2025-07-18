from pydantic import BaseModel
from sqlalchemy.orm import Mapped
from db.base import Base
class UserShem(BaseModel):
    name:str
    password:str

class UserModel(Base):
    __tablename__="Users"
    name:Mapped[str]
    password:Mapped[str]
