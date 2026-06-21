from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application Configuration
    """

    # Application
    APP_NAME: str = "OSM Business Finder"
    APP_VERSION: str = "1.0.0"
    APP_CONTACT_EMAIL: str = "georgegrace1987@gmail.com"

    # Database
    DATABASE_URL: str = Field(
        default="sqlite:///./osm_business.db"
    )

    # OSM Services
    NOMINATIM_URL: str = (
        "https://nominatim.openstreetmap.org"
    )

    OVERPASS_URL: str = (
        "https://overpass-api.de/api/interpreter"
    )

    # Request Settings
    REQUEST_TIMEOUT: int = 60

    # Cache
    CACHE_TTL_HOURS: int = 24

    # Frontend
    FRONTEND_URL: str = "http://localhost:5173"

    # Pagination
    DEFAULT_PAGE_SIZE: int = 50
    MAX_PAGE_SIZE: int = 500

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
