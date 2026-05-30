from contextlib import asynccontextmanager
from fastapi import FastAPI 
from src.books.router import book_router
from src.db.main import init_db
from src.auth.router import auth_router

@asynccontextmanager
async def life_span(app : FastAPI):
    print("Server is Starting...")
    await init_db()
    yield
    print("Server has been closed")


version = "v1"
app = FastAPI(
    title="Bookify",
    description="A REST API for a book review web service",
    version = version,
    lifespan=life_span
)

app.include_router(book_router,prefix="/api/{version}/books",tags=['books'])
app.include_router(auth_router,prefix="/api/{version}/auth",tags=['auth'])