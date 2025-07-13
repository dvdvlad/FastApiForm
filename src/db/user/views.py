from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.user.user import UserShem
from db.dbHelper import dbHelper
from .crud import createUser, getUser
router=APIRouter(prefix="/user",tags=["User"])

@router.get("/getUser")
async def getPostView(userId:int,session:AsyncSession = Depends(dbHelper.session_depends)): #type: ignore
    return await getUser(session=session,userID=userId)

@router.post("/")
async def createPostView(userArg:UserShem,session:AsyncSession = Depends(dbHelper.session_depends)): #type: ignore
    return await createUser(session=session,userArg=userArg)
