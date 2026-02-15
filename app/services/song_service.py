import uuid

from app.integrations.cloudinary_client import upload_file
from app.repositories.song_repository import SongRepository


class SongService:
    def __init__(self, song_repository: SongRepository) -> None:
        self.song_repository = song_repository

    def upload_song(
        self,
        *,
        song_file,
        thumbnail_file,
        artist: str,
        title: str,
        color_hex_code: str,
        user_id: str,
    ) -> dict:
        song_id = str(uuid.uuid4())

        song_res = upload_file(
            song_file,
            name=artist,
            resource_type="auto",
            folder=f"{artist}/{song_id}",
        )
        thumbnail_res = upload_file(
            thumbnail_file,
            name=artist,
            resource_type="image",
            folder=f"{artist}/{song_id}",
        )

        created_song = self.song_repository.create(
            artist=artist,
            title=title,
            color_hex_code=color_hex_code,
            song_url=song_res["url"],
            thumbnail_url=thumbnail_res["url"],
            user_id=uuid.UUID(user_id),
        )

        return {
            "id": str(created_song.id),
            "title": created_song.title,
            "artist": created_song.artist,
            "user_id": str(created_song.user_id),
            "song_url": created_song.song_url,
            "thumbnail_url": created_song.thumbnail_url,
            "color_hex_code": created_song.color_hex_code,
        }

    def list_songs(self):
        return self.song_repository.list_all()
