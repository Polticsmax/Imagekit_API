from fastapi import FastAPI
from app.database import engine,Base
from app.routers import auth,post as post_router,profile
from app.models import user
from app.models import post
app = FastAPI()


@app.on_event("startup")
async def startup_event():
    # Create database tables
    Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(post_router.router)
app.include_router(profile.router)



@app.get("/")
async def read_root():
    return {"message": "fastapi is connected to db and is running"}



