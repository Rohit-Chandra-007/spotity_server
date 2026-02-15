from fastapi import APIRouter, Depends, File, Form, UploadFile, status
from sqlalchemy.orm import Session

from app.api.dependencies import auth_middleware, get_db
from app.repositories.song_repository import SongRepository
from app.services.song_service import SongService

router = APIRouter(prefix="/song", tags=["song"])


@router.post("/upload", status_code=status.HTTP_201_CREATED)
def upload_song(
    song: UploadFile = File(...),
    thumbnail: UploadFile = File(...),
    artist: str = Form(...),
    title: str = Form(...),
    color_hex_code: str = Form(...),
    db: Session = Depends(get_db),
    auth_dict=Depends(auth_middleware),
):
    service = SongService(SongRepository(db))
    return service.upload_song(
        song_file=song.file,
        thumbnail_file=thumbnail.file,
        artist=artist,
        title=title,
        color_hex_code=color_hex_code,
        user_id=auth_dict["uid"],
    )


@router.get("/list", status_code=status.HTTP_200_OK)
def list_songs(db: Session = Depends(get_db), auth_dict=Depends(auth_middleware)):
    service = SongService(SongRepository(db))
    return service.list_songs()
