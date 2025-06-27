from pydantic import BaseModel

class Post(BaseModel):
    tittle:str
    content:str
