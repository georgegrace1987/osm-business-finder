import logging
from typing import Dict
from typing import List
from typing import Optional

import requests
from sqlalchemy.orm import Session

from app.config import settings
from app.classifiers.business_classifier import BusinessClassifier


logger = logging.getLogger(__name__)


class OSMService:
    """
    Business discovery service using Overpass API.
    """

    HEADERS = {
        "User-Agent": (
            "OSMBusinessFinder/1.0 "
            "(contact: admin@example.com)"
        )
    }

    SEARCH_TAGS = [
        "amenity",
        "shop",
        "office",
        "craft"
    ]

    @classmethod
    def search_businesses(
        cls,
        latitude: float,
        longitude: float,
        radius_meters: int,
        db: Optional[Session] = None
    ) -> List[Dict]:
        """
        Search businesses around a location.

        Returns:
        [
            {
                business_name,
                classification,
                address,
                email,
                phone,
                website,
                latitude,
                longitude,
                osm_id,
                osm_type,
                review_comments
            }
        ]
        """

        query = cls._build_query(
            latitude=latitude,
            longitude=longitude,
            radius=radius_meters
        )

        try:

            response = requests.post(
                settings.OVERPASS_URL,
                data=query,
                headers=cls.HEADERS,
                timeout=settings.REQUEST_TIMEOUT
            )

            response.raise_for_status()

            payload = response.json()

            elements = payload.get(
                "elements",
                []
            )

            logger.info(
                "Overpass returned %s elements",
                len(elements)
            )

            businesses = []

            for element in elements:

                normalized = cls._normalize_element(
                    element=element,
                    db=db
                )

                if normalized:
                    businesses.append(
                        normalized
                    )

            return businesses

        except requests.Timeout:

            logger.exception(
                "Overpass timeout"
            )

            raise RuntimeError(
                "Business search timed out."
            )

        except requests.RequestException as ex:

            logger.exception(
                "Overpass request failed"
            )

            raise RuntimeError(
                f"Overpass error: {str(ex)}"
            )

    @classmethod
    def _build_query(
        cls,
        latitude: float,
        longitude: float,
        radius: int
    ) -> str:
        """
        Build Overpass query.
        """

        return f"""
        [out:json][timeout:60];

        (
            node["amenity"](around:{radius},{latitude},{longitude});
            node["shop"](around:{radius},{latitude},{longitude});
            node["office"](around:{radius},{latitude},{longitude});
            node["craft"](around:{radius},{latitude},{longitude});

            way["amenity"](around:{radius},{latitude},{longitude});
            way["shop"](around:{radius},{latitude},{longitude});
            way["office"](around:{radius},{latitude},{longitude});
            way["craft"](around:{radius},{latitude},{longitude});

            relation["amenity"](around:{radius},{latitude},{longitude});
            relation["shop"](around:{radius},{latitude},{longitude});
            relation["office"](around:{radius},{latitude},{longitude});
            relation["craft"](around:{radius},{latitude},{longitude});
        );

        out center tags;
        """

    @classmethod
    def _normalize_element(
        cls,
        element: Dict,
        db: Optional[Session]
    ) -> Optional[Dict]:
        """
        Convert raw OSM element into
        standardized business object.
        """

        tags = element.get(
            "tags",
            {}
        )

        name = tags.get("name")

        if not name:
            return None

        lat = element.get("lat")
        lon = element.get("lon")

        if lat is None:
            lat = (
                element.get("center", {})
                .get("lat")
            )

        if lon is None:
            lon = (
                element.get("center", {})
                .get("lon")
            )

        if lat is None or lon is None:
            return None

        classification = (
            BusinessClassifier.classify(
                tags=tags,
                db=db
            )
        )

        address = cls._build_address(
            tags
        )

        return {
            "business_name": name,
            "classification": classification,
            "address": address,
            "email": tags.get(
                "email"
            ),
            "phone": (
                tags.get("phone")
                or tags.get("contact:phone")
            ),
            "website": (
                tags.get("website")
                or tags.get("contact:website")
            ),
            "latitude": lat,
            "longitude": lon,
            "osm_id": str(
                element.get("id")
            ),
            "osm_type": element.get(
                "type"
            ),
            "review_comments": None
        }

    @staticmethod
    def _build_address(
        tags: Dict
    ) -> str:
        """
        Construct readable address.
        """

        parts = []

        for key in [
            "addr:housenumber",
            "addr:street",
            "addr:suburb",
            "addr:city",
            "addr:state",
            "addr:postcode"
        ]:

            value = tags.get(key)

            if value:
                parts.append(
                    str(value)
                )

        return ", ".join(parts)