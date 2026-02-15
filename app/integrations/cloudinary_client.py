import cloudinary
import cloudinary.uploader

from app.core.config import settings


cloudinary.config(
    cloud_name=settings.CLOUDINARY_CLOUD_NAME,
    api_key=settings.CLOUDINARY_API_KEY,
    api_secret=settings.CLOUDINARY_API_SECRET,
    secure=settings.CLOUDINARY_SECURE,
)


def upload_file(file_obj, *, name: str, resource_type: str, folder: str) -> dict:
    return cloudinary.uploader.upload(
        file_obj,
        name=name,
        resource_type=resource_type,
        folder=folder,
    )
