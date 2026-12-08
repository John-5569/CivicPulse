from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager
from core.database import db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

@asynccontextmanager
async def lifespan(app: FastAPI): 
    await db.init_models()
    yield
    await db.close()

app = FastAPI(lifespan=lifespan)

@app.get("/status")
def status():
    return {"message : Backend Running Successfully."}

@app.get("/health")
async def health(session: AsyncSession=Depends(db.get_session)):
    result = await session.execute(text("SELECT 1"))
    return {"database_connected": result.scalar() == 1}