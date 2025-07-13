from .user import UserModel, UserShem
from sqlalchemy.ext.asyncio import AsyncSession

async def createUser(session:AsyncSession, userArg:UserShem)->UserModel:
    newUser=UserModel(**userArg.model_dump())
    session.add(newUser)
    await session.commit()
    await session.refresh(newUser)
    return newUser

async def getUser(session:AsyncSession, userID:int):
    res = session.get(UserModel,userID)
    return res
