from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.post.post import PostShems
from db.dbHelper import dbHelper
from .crud import getPost, createPost
router=APIRouter(prefix="/post",tags=["Post"])


@router.get("/getPost")
async def getPostView(postId:int,session:AsyncSession = Depends(dbHelper.session_depends)): #type: ignore
    return await getPost(session=session,postID=postId)

@router.post("/")
async def createPostView(postArg:PostShems,session:AsyncSession = Depends(dbHelper.session_depends)): #type: ignore
    print("NNresR")
    return await createPost(session=session,postArg=postArg)
