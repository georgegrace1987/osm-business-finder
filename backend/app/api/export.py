from typing import Optional

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from fastapi.responses import StreamingResponse

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.business import Business
from app.models.search_history import SearchHistory

from app.exports import CSVExporter


router = APIRouter(
    prefix="/api/export",
    tags=["Export"]
)


@router.get("/results/{search_id}")
def export_results(
    search_id: str,
    classification: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Export search results to CSV.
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

    rows = query.all()

    export_rows = []

    for row in rows:

        export_rows.append(
            {
                "business_name": row.business_name,
                "classification": row.classification,
                "address": row.address,
                "email": row.email,
                "phone": row.phone,
                "website": row.website,
                "latitude": row.latitude,
                "longitude": row.longitude,
                "searched_at": (
                    search.searched_at.isoformat()
                    if search.searched_at
                    else ""
                )
            }
        )

    csv_content = (
        CSVExporter.generate_csv(
            export_rows
        )
    )

    filename = (
        f"results_{search_id}.csv"
    )

    return StreamingResponse(
        iter([csv_content]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
            f'attachment; filename="{filename}"'
        }
    )


@router.get("/history/{search_id}")
def export_history(
    search_id: str,
    db: Session = Depends(get_db)
):
    """
    Export historical search data.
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

    rows = (
        db.query(Business)
        .filter(
            Business.search_id == search_id
        )
        .all()
    )

    export_rows = []

    for row in rows:

        export_rows.append(
            {
                "business_name": row.business_name,
                "classification": row.classification,
                "address": row.address,
                "email": row.email,
                "phone": row.phone,
                "website": row.website,
                "latitude": row.latitude,
                "longitude": row.longitude,
                "searched_at": (
                    search.searched_at.isoformat()
                    if search.searched_at
                    else ""
                )
            }
        )

    csv_content = (
        CSVExporter.generate_csv(
            export_rows
        )
    )

    filename = (
        f"history_{search_id}.csv"
    )

    return StreamingResponse(
        iter([csv_content]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
            f'attachment; filename="{filename}"'
        }
    )
