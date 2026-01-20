from sqlalchemy import Column , Integer , String , ForeignKey
from app.database import Base

class Post(Base):
    __tablename__="posts"

    post_id=Column(Integer,primary_key=True,index=True)
    title=Column(String,nullable=False)

    image_url=Column(String,nullable=True)
    image_id=Column(String,nullable=True)
    
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)              
    