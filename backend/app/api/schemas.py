from typing import List
from typing import Optional

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field


class SearchRequest(BaseModel):
    city: str = Field(..., min_length=2, max_length=100)
    locality: str = Field(..., min_length=2, max_length=200)
    radius_meters: int = Field(..., ge=100, le=50000)


class BusinessResponse(BaseModel):
    business_id: Optional[str] = None
    business_name: str
    classification: str
    address: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    latitude: float
    longitude: float
    osm_id: str
    osm_type: str
    review_comments: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class SearchResponse(BaseModel):
    search_id: str
    city: str
    locality: str
    radius_meters: int
    total_results: int
    businesses: List[BusinessResponse]


class SearchHistoryResponse(BaseModel):
    search_id: str
    city: str
    locality: str
    radius_meters: int
    total_results: int
    searched_at: str


class PaginatedHistoryResponse(BaseModel):
    total_records: int
    page: int
    page_size: int
    data: List[SearchHistoryResponse]


class PaginatedBusinessResponse(BaseModel):
    total_records: int
    page: int
    page_size: int
    data: List[BusinessResponse]


class ErrorResponse(BaseModel):
    error: str
    message: str
