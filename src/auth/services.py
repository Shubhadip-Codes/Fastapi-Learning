from pydantic import BaseModel
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select

from src.auth.models import User
from src.auth.schemas import CreateUser
from src.auth.utils import generate_hash_password

class UserServices():
    async def get_user_by_email(self,email:str,session:AsyncSession):
        statement = select(User).where(User.email == email)
        result = await session.exec(statement)
        user = result.first()
        return user
    

    async def user_exist(self,email : str ,session:AsyncSession)->bool:
        user =  await self.get_user_by_email(email,session)
        return user is not None
    
    async def create_user(self,user_data : CreateUser, session : AsyncSession):
        new_user_dict = user_data.model_dump()
        new_user = User(
            **new_user_dict
        )

        new_user.password = generate_hash_password(new_user_dict['password'])
        session.add(new_user)
        await session.commit()
        return new_user
