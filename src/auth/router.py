from fastapi import APIRouter, Depends, HTTPException,status
from src.auth.schemas import CreateUser, UserResponse
from src.auth.services import UserServices
from sqlmodel.ext.asyncio.session import AsyncSession

from src.db.main import get_session

auth_router = APIRouter()


user_services = UserServices()

@auth_router.post(
    '/signup',
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_new_user(user_data:CreateUser,session:AsyncSession = Depends(get_session)):
    email = user_data.email
    user_exist = await user_services.user_exist(email,session)
    if user_exist:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="User already exists")
    
    new_user = await user_services.create_user(user_data,session)
    return new_user
