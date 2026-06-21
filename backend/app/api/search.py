from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.api.schemas import (
    SearchRequest,
    SearchResponse,
    BusinessResponse
)

from app.models.search_history import SearchHistory
from app.models.business import Business

from app.services import (
    LocationService,
    OSMService
)

router = APIRouter(
    prefix="/api",
    tags=["Search"]
)


@router.post(
    "/search",
    response_model=SearchResponse
)
def search_businesses(
    request: SearchRequest,
    db: Session = Depends(get_db)
):
    """
    Search businesses within a radius.
    """

    try:
        location = LocationService.get_coordinates(
            city=request.city,
            locality=request.locality,
            db=db
        )

        if not location:
            raise HTTPException(
                status_code=404,
                detail="Location not found"
            )

        businesses = OSMService.search_businesses(
            latitude=location["latitude"],
            longitude=location["longitude"],
            radius_meters=request.radius_meters,
            db=db
        )

        search_record = SearchHistory(
            city=request.city,
            locality=request.locality,
            radius_meters=request.radius_meters,
            total_results=len(businesses)
        )

        db.add(search_record)
        db.commit()
        db.refresh(search_record)

        for item in businesses:
            business = Business(
                search_id=search_record.search_id,
                business_name=item["business_name"],
                classification=item["classification"],
                address=item["address"],
                email=item["email"],
                phone=item["phone"],
                website=item["website"],
                latitude=item["latitude"],
                longitude=item["longitude"],
                osm_id=item["osm_id"],
                osm_type=item["osm_type"],
                review_comments=item["review_comments"]
            )

            db.add(business)

        db.commit()

        response_businesses = []

        for item in businesses:
            response_businesses.append(
                BusinessResponse(
                    business_name=item["business_name"],
                    classification=item["classification"],
                    address=item["address"],
                    email=item["email"],
                    phone=item["phone"],
                    website=item["website"],
                    latitude=item["latitude"],
                    longitude=item["longitude"],
                    osm_id=item["osm_id"],
                    osm_type=item["osm_type"],
                    review_comments=item["review_comments"]
                )
            )

        return SearchResponse(
            search_id=search_record.search_id,
            city=request.city,
            locality=request.locality,
            radius_meters=request.radius_meters,
            total_results=len(response_businesses),
            businesses=response_businesses
        )

    except HTTPException:
        raise

    except Exception as ex:

        raise HTTPException(
            status_code=500,
            detail=str(ex)
        )
