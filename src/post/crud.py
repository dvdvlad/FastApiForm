from .post import PostShems,PostModels
from sqlalchemy.ext.asyncio import AsyncSession
async def createPost(session:AsyncSession, postArg:PostShems)->PostModels:
    newPost=PostModels(**postArg.model_dump())
    session.add(newPost)
    await session.commit()
    await session.refresh(newPost)
    return newPost

async def getPost(session:AsyncSession, postID:int):
    res = await session.get(PostModels,postID)
    return res
