from imagekitio import ImageKit
from app.config import IMAGEKIT_PRIVATE_KEY

imagekit = ImageKit(
     private_key=IMAGEKIT_PRIVATE_KEY
)


def upload_image(file,file_name:str):
    result = imagekit.files.upload(file=file,file_name=file_name)

    return result.url , result.file_id


def delete_image(file_id:str):
    imagekit.files.delete(file_id=file_id)

