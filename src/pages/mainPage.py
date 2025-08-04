from fastapi.params import Depends
from post.post import PostModels
from pages.basedPage import basePage
from db import dbHelper

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

async def getAllPost(session:AsyncSession = Depends(dbHelper.session_depends)):
    stm = select(PostModels).options(joinedload(PostModels.owner))
    res = await session.execute(stm)
    res =res.scalars()
    return res.all()


mainPage = basePage(name="allPost",contextFunc=getAllPost)
