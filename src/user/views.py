from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .user import UserShem
from db.dbHelper import dbHelper
from .crud import createUser, getUser, getUserPosts
router=APIRouter(prefix="/user",tags=["User"])

@router.get("/getUser")
async def getUserView(userId:int,session:AsyncSession = Depends(dbHelper.session_depends)): #type: ignore
    return await getUser(session=session,userID=userId)

@router.post("/")
async def createUserView(userArg:UserShem,session:AsyncSession = Depends(dbHelper.session_depends)): #type: ignore
    return await createUser(session=session,userArg=userArg)
@router.get("/usersPost")
async def getUserPostsView(userID:int,session:AsyncSession = Depends(dbHelper.session_depends)): #type: ignore
    return await getUserPosts(userID=userID,session=session)
