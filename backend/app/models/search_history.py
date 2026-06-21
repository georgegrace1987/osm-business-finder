import uuid

from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import DateTime

from sqlalchemy.sql import func

from app.database import Base


class SearchHistory(Base):
    """
    Stores user search history
    """

    __tablename__ = "search_history"

    search_id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    city = Column(
        String(100),
        nullable=False,
        index=True
    )

    locality = Column(
        String(200),
        nullable=False,
        index=True
    )

    radius_meters = Column(
        Integer,
        nullable=False
    )

    total_results = Column(
        Integer,
        default=0
    )

    searched_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True
    )

    def __repr__(self):
        return (
            f"<SearchHistory("
            f"search_id={self.search_id}, "
            f"city={self.city}, "
            f"locality={self.locality}"
            f")>"
        )