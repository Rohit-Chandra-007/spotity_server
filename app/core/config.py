import os


class Settings:
    DB_USER: str = os.getenv("DB_USER", "chand")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "root")
    DB_HOST: str = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT: int = int(os.getenv("DB_PORT", "5432"))
    DB_NAME: str = os.getenv("DB_NAME", "spotify_db")

    DEV_RESET_DB: bool = os.getenv("DEV_RESET_DB", "").lower() in ("1", "true", "yes")

    JWT_SECRET: str = os.getenv("JWT_SECRET", "secret")
    JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM", "HS256")

    CLOUDINARY_CLOUD_NAME: str = os.getenv("CLOUDINARY_CLOUD_NAME", "dmkxt0kdp")
    CLOUDINARY_API_KEY: str = os.getenv("CLOUDINARY_API_KEY", "524145254982298")
    CLOUDINARY_API_SECRET: str = os.getenv(
        "CLOUDINARY_API_SECRET", "goI-DNQkQaBe1U5ONJl90CaRsxA"
    )
    CLOUDINARY_SECURE: bool = os.getenv("CLOUDINARY_SECURE", "true").lower() in (
        "1",
        "true",
        "yes",
    )

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )


settings = Settings()
