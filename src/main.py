from fastapi import FastAPI
from db import *
from db.post.crud import createPost
from db.dbHelper import dbHelper
from db.post.post import PostShems
app=FastAPI()
app.include_router(postRouter)
app.include_router(userRouter)

@app.on_event("startup")
async def on_startup():
    async with dbHelper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
