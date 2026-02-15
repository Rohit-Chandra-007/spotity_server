import uuid

from sqlalchemy.orm import Session

from app.models.song import Song


class SongRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(
        self,
        *,
        artist: str,
        title: str,
        color_hex_code: str,
        song_url: str,
        thumbnail_url: str,
        user_id: uuid.UUID,
    ) -> Song:
        song = Song(
            artist=artist,
            title=title,
            color_hex_code=color_hex_code,
            song_url=song_url,
            thumbnail_url=thumbnail_url,
            user_id=user_id,
        )
        self.db.add(song)
        self.db.commit()
        self.db.refresh(song)
        return song

    def list_all(self) -> list[Song]:
        return self.db.query(Song).all()
