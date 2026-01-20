from fastapi import APIRouter,Depends
from app.models.user import User
from app.utils.auth import get_current_user


router=APIRouter(prefix="/profile",tags=["Profile"])

@router.get("/")
def get_profile(current_user:User=Depends(get_current_user)):
    return {
        "user_id":current_user.id,
        "email":current_user.email
        }


