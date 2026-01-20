from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError,jwt
from sqlalchemy.orm import Session

from app.database import sessionlocal
from app.models.user import User
from app.utils.jwt import SECRET_KEY,ALGORITHM

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
        token:str=Depends(oauth2_scheme),
        db:Session=Depends(get_db)
):
        try:
            payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
            email:str=payload.get("sub")
            if email is None:
                 raise HTTPException(
                      status_code=status.HTTP_401_UNAUTHORIZED,
                      detail="Invalid token"
            )

        except JWTError:
             raise HTTPException(
                  status_code=status.HTTP_401_UNAUTHORIZED,
                  detail="Invalid token"

             )
        user=db.query(User).filter(User.email==email).first()

        if user is None:
            raise HTTPException(
                 status_code=status.HTTP_401_UNAUTHORIZED,
                 detail="User not found"
            )
        return user