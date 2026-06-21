from typing import Optional

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy import asc
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.database import get_db

from app.api.schemas import PaginatedBusinessResponse
from app.models.business import Business
from app.models.search_history import SearchHistory

router = APIRouter(
    prefix="/api/results",
    tags=["Results"]
)


ALLOWED_SORT_COLUMNS = {
    "business_name": Business.business_name,
    "classification": Business.classification,
    "created_at": Business.created_at
}


@router.get(
    "/{search_id}",
    response_model=PaginatedBusinessResponse
)
def get_results(
    search_id: str,
    page: int = 1,
    page_size: int = 50,
    classification: Optional[str] = None,
    sort_by: str = "business_name",
    sort_order: str = "asc",
    db: Session = Depends(get_db)
):
    """
    Retrieve businesses for a search.
    """

    search = (
        db.query(SearchHistory)
        .filter(
            SearchHistory.search_id == search_id
        )
        .first()
    )

    if not search:
        raise HTTPException(
            status_code=404,
            detail="Search not found"
        )

    if page < 1:
        page = 1

    if page_size < 1:
        page_size = 50

    if page_size > 500:
        page_size = 500

    query = (
        db.query(Business)
        .filter(
            Business.search_id == search_id
        )
    )

    if classification:

        query = query.filter(
            Business.classification == classification
        )

    total_records = query.count()

    sort_column = (
        ALLOWED_SORT_COLUMNS.get(
            sort_by,
            Business.business_name
        )
    )

    if sort_order.lower() == "desc":

        query = query.order_by(
            desc(sort_column)
        )

    else:

        query = query.order_by(
            asc(sort_column)
        )

    rows = (
        query.offset(
            (page - 1) * page_size
        )
        .limit(page_size)
        .all()
    )

    return {
        "search_id": search_id,
        "total_records": total_records,
        "page": page,
        "page_size": page_size,
        "data": rows
    }
