from fastapi import APIRouter,Depends,HTTPException,status,UploadFile,File,Response
from sqlalchemy.orm import Session
from app.utils.imagekit import upload_image,delete_image

from app.models.post import Post
from app.models.user import User
from app.dependencies import get_db
from app.schemas.post import PostUpdate, PostResponse
from app.utils.auth import get_current_user

router=APIRouter(prefix="/posts",tags=["Posts"])

@router.post("/", response_model=PostResponse)
def create_post(
    title:str,
    image:UploadFile=File(...),
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    

    image_url,image_id=upload_image(
            image.file,
            image.filename
    )

    post=Post(
        title=title,
        user_id=current_user.id,
        image_url=image_url,
        image_id=image_id
    )
     
    db.add(post)
    db.commit()
    db.refresh(post)
     
    return post



@router.put("/{post_id}/content")
def update_post_content(
    post_id: int,
    post_update: PostUpdate,
    response: Response,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    post = db.query(Post).filter(Post.post_id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="Not authorized to update this post"
        )

    post.title = post_update.title
    db.commit()
    db.refresh(post)

    response.headers["X-Post-ID"] = str(post.post_id)
    response.headers["X-Image-ID"] = post.image_id or ""
    response.headers["X-Image-URL"] = post.image_url or ""
    response.headers["X-Title"] = post.title

    return {"detail": "Post content updated successfully"}


@router.put("/{post_id}/image")
def update_post_image(
    post_id: int,
    response: Response,
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    post = db.query(Post).filter(Post.post_id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="Not authorized to update this post"
        )

    # Delete the old image from ImageKit
    if post.image_id:
        delete_image(post.image_id)

    # Upload the new image to ImageKit
    image_url, image_id = upload_image(image.file, image.filename)

    # Update the post
    post.image_url = image_url
    post.image_id = image_id

    db.commit()
    db.refresh(post)

    response.headers["X-Post-ID"] = str(post.post_id)
    response.headers["X-Image-ID"] = post.image_id or ""
    response.headers["X-Image-URL"] = post.image_url or ""
    response.headers["X-Title"] = post.title

    return {"detail": "Post image updated successfully"}


@router.delete("/{post_id}")
def delete_post(
    post_id:int,
    response: Response,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)

):
    post=db.query(Post).filter(Post.post_id==post_id).first()

    if not post:
        raise HTTPException(status_code=404,detail="Post not found")
    
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403,detail="Not authorized to delete this post")
    
    response.headers["X-Post-ID"] = str(post.post_id)
    response.headers["X-Image-ID"] = post.image_id or ""
    response.headers["X-Image-URL"] = post.image_url or ""
    response.headers["X-Title"] = post.title
    
    if post.image_id:
        delete_image(post.image_id)

    db.delete(post)
    db.commit()

    return {"detail":"Post deleted successfully"}


@router.get("/me", response_model=list[PostResponse])
def get_user_posts(
    response: Response,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    posts = db.query(Post).filter(Post.user_id == current_user.id).order_by(Post.post_id.desc()).all()
    if posts:
        post = posts[0]
        response.headers["X-Post-ID"] = str(post.post_id)
        response.headers["X-Image-ID"] = post.image_id or ""
        response.headers["X-Image-URL"] = post.image_url or ""
        response.headers["X-Title"] = post.title
    return posts