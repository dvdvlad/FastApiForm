from fastapi import FastAPI, Request
from starlette.responses import HTMLResponse
from db import Base, dbHelper
from user import userRouter
from post import postRouter
from pages import pagesRouter
app=FastAPI()
app.include_router(postRouter)
app.include_router(userRouter)
app.include_router(pagesRouter)

@app.on_event("startup")
async def on_startup():
    async with dbHelper.engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
