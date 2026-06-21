import uuid

from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import UniqueConstraint

from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base

class Business(Base):
    """
    Business records discovered from OSM.
    """

    __tablename__ = "businesses"

    business_id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    search_id = Column(
        String(36),
        ForeignKey(
            "search_history.search_id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    business_name = Column(
        String(500),
        nullable=False,
        index=True
    )

    classification = Column(
        String(100),
        nullable=False,
        index=True
    )

    address = Column(
        Text,
        nullable=True
    )

    email = Column(
        String(255),
        nullable=True,
        index=True
    )

    phone = Column(
        String(100),
        nullable=True,
        index=True
    )

    website = Column(
        String(500),
        nullable=True
    )

    latitude = Column(
        Float,
        nullable=False,
        index=True
    )

    longitude = Column(
        Float,
        nullable=False,
        index=True
    )

    review_comments = Column(
        Text,
        nullable=True
    )

    osm_id = Column(
        String(50),
        nullable=False,
        index=True
    )

    osm_type = Column(
        String(20),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    search = relationship(
        "SearchHistory",
        backref="businesses"
    )

    __table_args__ = (
        UniqueConstraint(
            "search_id",
            "osm_id",
            name="uq_search_osm"
        ),
    )

    def __repr__(self):
        return (
            f"<Business("
            f"name={self.business_name}, "
            f"classification={self.classification}"
            f")>"
        )
