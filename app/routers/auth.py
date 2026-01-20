from fastapi import APIRouter , Depends,HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.user import User
from app.utils.password import hash_password
from app.utils.password import verify_password
from app.utils.jwt import create_access_token




router=APIRouter(prefix="/auth",tags=["Auth"])

@router.post("/signup")
def signup(email:str,password:str,db:Session=Depends(get_db)):
    existing_user=db.query(User).filter(User.email==email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="Email already exists")

    new_user=User(email=email,password=hash_password(password))

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"id":new_user.id,"email":new_user.email}


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid creentials")

    access_token = create_access_token(data={"sub": user.email})

    return {"access_token": access_token, "token_type": "bearer"}


 