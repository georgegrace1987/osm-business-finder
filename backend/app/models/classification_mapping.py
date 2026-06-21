import uuid

from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime

from sqlalchemy.sql import func

from app.database import Base


class ClassificationMapping(Base):
    """
    Maps OSM tags to business classifications.

    Example:

    amenity=restaurant -> Restaurant
    shop=tailor -> Tailor
    office=architect -> Architect
    """

    __tablename__ = "classification_mapping"

    mapping_id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    osm_key = Column(
        String(100),
        nullable=False,
        index=True
    )

    osm_value = Column(
        String(200),
        nullable=False,
        index=True
    )

    classification = Column(
        String(200),
        nullable=False,
        index=True
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    def __repr__(self):
        return (
            f"<ClassificationMapping("
            f"{self.osm_key}={self.osm_value}"
            f" -> "
            f"{self.classification}"
            f")>"
        )