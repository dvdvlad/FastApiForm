from post.post import PostModels
from .user import UserModel, UserShem
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
async def createUser(session:AsyncSession, userArg:UserShem)->UserModel:
    newUser=UserModel(**userArg.model_dump())
    session.add(newUser)
    await session.commit()
    await session.refresh(newUser)
    return newUser

async def getUser(session:AsyncSession, userID:int) -> UserModel:
    res = await session.get(UserModel,userID)
    return res

async def getUserPosts(session:AsyncSession, userID:int) ->List["PostModels"]|None: #type: ignore
    stm = select(UserModel).where(UserModel.id == userID)
    res = await session.execute(stm)
    user: UserModel = res.scalar_one()
    userPost = await user.awaitable_attrs.posts
    return userPost
