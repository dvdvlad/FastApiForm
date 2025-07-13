from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.post.post import PostShems
from db.dbHelper import dbHelper
from .crud import createUser, getUser
router=APIRouter(prefix="/user",tags=["User"])

@router.get("/getUser")
async def getPostView(postId:int,session:AsyncSession = Depends(dbHelper.session_depends)):
    return await getPost(session=session,postID=postId)

@router.post("/")
async def createPostView(postArg:PostShems,session:AsyncSession = Depends(dbHelper.session_depends)):
    print("NNresR")
    return await createPost(session=session,postArg=postArg)
