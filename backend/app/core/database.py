from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeModel
from typing import AsyncGenerator
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.get("DATABASE_URL")


class Base(DeclarativeModel):
    pass

class DatabaseManager:

    def __init__(self, database_url: str):
        self.engine = create_async_engine(database_url, echo=True)
        self.session_factory = async_sessionmaker(bind=self.engine, class_=AsyncSession, expire_on_commit=False)

    async def init_models(self):
        async with self.engine.being() as conn:
            await conn.run_async(Base.metadata.create_all)

    async def close(self):
        await self.engine.dispose()

    async def get_session(self) -> AsyncGenerator[AsyncSession, None]:
        async with self.session_factory as session:
            try:
                yield session
            except Exception:
                await session.rollback()
                raise
    

db = DatabaseManager(DATABASE_URL)

