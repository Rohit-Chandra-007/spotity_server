import uuid

from pydantic import BaseModel


class SongRead(BaseModel):
    id: uuid.UUID
    title: str
    artist: str
    user_id: uuid.UUID
    song_url: str
    thumbnail_url: str
    color_hex_code: str

    class Config:
        from_attributes = True
