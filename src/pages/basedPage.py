import asyncio
from fastapi.templating import Jinja2Templates
from fastapi import Request,APIRouter, Depends

router = APIRouter(prefix="",tags=["pages"])
template = Jinja2Templates(directory="src/templates/")
class basePage():
    def __init__(self,name: str,contextFunc):
        self.name = name
        self.contextFunc = contextFunc
        @router.get(f"/{self.name}")
        async def viewPage(request: Request, context = Depends(self.contextFunc)):
            return template.TemplateResponse(name=f"{self.name}.html",context={"request": request,"context": context})
