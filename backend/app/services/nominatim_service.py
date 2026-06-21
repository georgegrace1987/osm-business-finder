import logging
from typing import Dict
from typing import Optional

import requests

from app.config import settings


logger = logging.getLogger(__name__)


class NominatimService:
    """
    Geocoding service using OpenStreetMap Nominatim.
    """

    HEADERS = {
        "User-Agent": (
            f"{settings.APP_NAME}/{settings.APP_VERSION} "
            f"({settings.APP_CONTACT_EMAIL})"
        ),
        "Accept": "application/json",
        "Accept-Language": "en-US,en;q=0.9"
    }

    @classmethod
    def geocode(
        cls,
        city: str,
        locality: str
    ) -> Optional[Dict]:
        """
        Convert city + locality into coordinates.

        Returns:
        {
            "display_name": "...",
            "latitude": 19.1136,
            "longitude": 72.8697
        }
        """

        query = f"{locality}, {city}, India"

        try:

            response = requests.get(
                f"{settings.NOMINATIM_URL}/search",
                params={
                    "q": query,
                    "format": "jsonv2",
                    "limit": 1,
                    "addressdetails": 1
                },
                headers=cls.HEADERS,
                timeout=settings.REQUEST_TIMEOUT
            )

            response.raise_for_status()

            results = response.json()

            if not results:
                logger.warning(
                    "Location not found: %s",
                    query
                )
                return None

            item = results[0]

            return {
                "display_name": item.get(
                    "display_name"
                ),
                "latitude": float(
                    item["lat"]
                ),
                "longitude": float(
                    item["lon"]
                )
            }

        except requests.Timeout:

            logger.exception(
                "Nominatim timeout for query=%s",
                query
            )

            raise RuntimeError(
                "Location lookup timed out."
            )

        except requests.HTTPError as ex:

            status_code = getattr(
                ex.response,
                "status_code",
                None
            )

            if status_code == 403:
                raise RuntimeError(
                    "Nominatim rejected the request (403). "
                    "Set APP_CONTACT_EMAIL to a real email and "
                    "check Nominatim usage policy."
                ) from ex

            logger.exception(
                "Nominatim HTTP error"
            )

            raise RuntimeError(
                f"Nominatim error: {str(ex)}"
            ) from ex

        except requests.RequestException as ex:

            logger.exception(
                "Nominatim request failed"
            )

            raise RuntimeError(
                f"Nominatim error: {str(ex)}"
            ) from ex

    @classmethod
    def reverse_geocode(
        cls,
        latitude: float,
        longitude: float
    ) -> Optional[Dict]:
        """
        Reverse geocode coordinates.

        Returns:
        {
            "display_name": "...",
            "city": "...",
            "state": "..."
        }
        """

        try:

            response = requests.get(
                f"{settings.NOMINATIM_URL}/reverse",
                params={
                    "lat": latitude,
                    "lon": longitude,
                    "format": "jsonv2",
                    "addressdetails": 1
                },
                headers=cls.HEADERS,
                timeout=settings.REQUEST_TIMEOUT
            )

            response.raise_for_status()

            result = response.json()

            address = result.get(
                "address",
                {}
            )

            return {
                "display_name": result.get(
                    "display_name"
                ),
                "city": (
                    address.get("city")
                    or address.get("town")
                    or address.get("village")
                ),
                "state": address.get(
                    "state"
                ),
                "country": address.get(
                    "country"
                )
            }

        except requests.RequestException:

            logger.exception(
                "Reverse geocoding failed"
            )

            return None
