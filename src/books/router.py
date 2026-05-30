from typing import List
from fastapi import APIRouter, Depends, HTTPException ,status
from src.books.book_data import books
from src.books.schemas import BookCreate, BookModel, BookUpdate
from src.books.services import BookServices
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession

book_router = APIRouter()
book_services = BookServices()


@book_router.get('/',response_model=List[BookModel])
async def get_all_books(session : AsyncSession = Depends(get_session)):
    book = await book_services.get_all_books(session)
    return book 

@book_router.get('/{id}',response_model=BookModel)
async def get_book(id : str,session : AsyncSession = Depends(get_session)):
    book = await book_services.get_book(id,session)
    if book:
        return book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")

@book_router.post('/',status_code=status.HTTP_201_CREATED,response_model=BookModel)
async def create_book(book_data:BookCreate,session : AsyncSession = Depends(get_session)):
    new_book = await book_services.create_book(book_data,session)
    return new_book
    

@book_router.patch('/{id}')
async def update_book(id : str, book_update : BookUpdate,session : AsyncSession = Depends(get_session)):
    book = await book_services.update_book(id,book_update,session)
    if book:
        return book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")

@book_router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(id : str,session : AsyncSession = Depends(get_session)):
    delete_book = await book_services.delete_book(id,session)
    if delete_book is not None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The book is not found..:(")
    else:
        return {}