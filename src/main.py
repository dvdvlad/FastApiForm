from fastapi import FastAPI
from dbHelper import dbHelper
from post import PostModels
from user import UserModel
from base import Base
app=FastAPI()

@app.on_event("startup")
async def on_startup():
    async with dbHelper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
