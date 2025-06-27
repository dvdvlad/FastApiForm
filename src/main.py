from fastapi import FastAPI
from Posts.views import router as PostRouter
app=FastAPI()
app.include_router(PostRouter)
