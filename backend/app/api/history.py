from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.api.schemas import PaginatedHistoryResponse
from app.api.schemas import SearchHistoryResponse
from app.models.search_history import SearchHistory

router = APIRouter(
    prefix="/api/history",
    tags=["History"]
)


@router.get(
    "",
    response_model=PaginatedHistoryResponse
)
def get_search_history(
    page: int = 1,
    page_size: int = 25,
    db: Session = Depends(get_db)
):
    """
    Paginated search history.
    """

    if page < 1:
        page = 1

    if page_size < 1:
        page_size = 25

    if page_size > 100:
        page_size = 100

    query = db.query(
        SearchHistory
    )

    total_records = query.count()

    rows = (
        query.order_by(
            SearchHistory.searched_at.desc()
        )
        .offset(
            (page - 1) * page_size
        )
        .limit(page_size)
        .all()
    )

    return {
        "total_records": total_records,
        "page": page,
        "page_size": page_size,
        "data": [
            SearchHistoryResponse(
                search_id=row.search_id,
                city=row.city,
                locality=row.locality,
                radius_meters=row.radius_meters,
                total_results=row.total_results,
                searched_at=(
                    row.searched_at.isoformat()
                    if row.searched_at else ""
                )
            )
            for row in rows
        ]
    }


@router.get(
    "/{search_id}",
    response_model=SearchHistoryResponse
)
def get_search_by_id(
    search_id: str,
    db: Session = Depends(get_db)
):
    """
    Retrieve specific search.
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

    return SearchHistoryResponse(
        search_id=search.search_id,
        city=search.city,
        locality=search.locality,
        radius_meters=search.radius_meters,
        total_results=search.total_results,
        searched_at=(
            search.searched_at.isoformat()
            if search.searched_at else ""
        )
    )
