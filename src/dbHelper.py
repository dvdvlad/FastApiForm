from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


class DbHelper:
    def __init__(self):
        self.engine=create_async_engine(url="sqlite+aiosqlite:///test.db",echo=True)
        self.session_factory=async_sessionmaker(bind=self.engine,autoflush=False)

dbHelper=DbHelper()
