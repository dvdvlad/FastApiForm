from .post import PostShems,PostModels
from sqlalchemy.ext.asyncio import AsyncSession
async def createPost(session:AsyncSession, postArg:PostShems)->PostModels:
    print("test1")
    newPost=PostModels(**postArg.model_dump())
    print("test2")
    session.add(newPost)
    print("test3")
    await session.commit()
    print("test4")
    await session.refresh(newPost)
    return newPost

async def getPost(session:AsyncSession, postID:int):
    res = await session.get(PostModels,postID)
    return res
