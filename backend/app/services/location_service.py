from sqlalchemy.orm import Session

from app.models.location import Location
from app.services.nominatim_service import NominatimService


class LocationService:

    @staticmethod
    def get_coordinates(
        city: str,
        locality: str,
        db: Session
    ):
        location = (
            db.query(Location)
            .filter(
                Location.city == city,
                Location.locality == locality
            )
            .first()
        )

        if location:
            return {
                "latitude": location.latitude,
                "longitude": location.longitude
            }

        resolved = NominatimService.geocode(
            city=city,
            locality=locality
        )

        if not resolved:
            return None

        db.add(
            Location(
                city=city,
                locality=locality,
                latitude=resolved["latitude"],
                longitude=resolved["longitude"]
            )
        )
        db.commit()

        return {
            "latitude": resolved["latitude"],
            "longitude": resolved["longitude"]
        }
