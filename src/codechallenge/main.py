from fastapi import FastAPI
from contextlib import asynccontextmanager
import uvicorn
from codechallenge.core.db import create_db_and_tables
from codechallenge.api.routes import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(router)

def main():
    uvicorn.run("codechallenge.main:app", host="0.0.0.0", port=8000, reload=True)