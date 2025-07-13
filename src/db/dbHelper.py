from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, async_scoped_session
from asyncio import current_task


class DbHelper:
    def __init__(self):
        self.engine=create_async_engine(url="sqlite+aiosqlite:///test.db",echo=True)
        self.session_factory=async_sessionmaker(bind=self.engine,autoflush=False)
    def get_scoped_session(self):
        session=async_scoped_session(
            session_factory=self.session_factory,
            scopefunc=current_task
        )
        return session
    async def session_depends(self):
        async with self.session_factory() as session:
            yield session
            await session.close()
dbHelper=DbHelper()
