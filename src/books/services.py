from sqlmodel import desc, select
from sqlmodel.ext.asyncio.session import AsyncSession
import uuid
from src.books.models import Book
from src.books.schemas import BookCreate, BookUpdate
from datetime import datetime 

class BookServices():
    async def get_all_books(self,session : AsyncSession):
        statement = select(Book).order_by(desc(Book.created_at))
        result = await session.exec(statement)
        return result.all()

    async def get_book(self,book_id : str,session : AsyncSession):
        statement = select(Book).where(book_id == Book.uid)
        result = await session.exec(statement)
        book = result.first()
        return book if book is not None else None

    async def create_book(self,book_data : BookCreate, session : AsyncSession):
        book_data_dict = book_data.model_dump()
        new_book = Book(
            **book_data_dict
        )
        new_book.published_date = datetime.strptime(book_data_dict['published_date'],"%Y-%m-%d")
        session.add(new_book)
        await session.commit()
        return new_book

    async def update_book(self,book_id : str, book_data : BookUpdate,session : AsyncSession):
        book_update = await self.get_book(book_id,session)

        book_update_dict = book_data.model_dump()
        for k,v in book_update_dict.items():
            setattr(book_update,k,v)

        await session.commit()
        return book_update

    async def delete_book(self,book_id : uuid, session : AsyncSession):
        book_delete = await self.get_book(book_id,session)
        if book_delete is not None:
            await session.delete(book_delete)
            await session.commit()
        else:
            return None
        
