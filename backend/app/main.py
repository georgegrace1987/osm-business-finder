from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.responses import Response

from app.config import settings
from app.database import init_db

from app.api.search import router as search_router
from app.api.results import router as results_router
from app.api.history import router as history_router
from app.api.export import router as export_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Startup tasks
    """

    init_db()

    yield

    """
    Shutdown tasks
    """
    pass


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="OSM Business Finder API",
    lifespan=lifespan
)


# CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


# Health Check

@app.get(
    "/health",
    tags=["Health"]
)
def health_check():

    return {
        "status": "UP",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


# Root Endpoint

@app.get("/")
def root():

    return RedirectResponse(
        url=settings.FRONTEND_URL,
        status_code=307
    )


@app.get("/api", include_in_schema=False)
def api_root():

    return {
        "message": "OSM Business Finder API",
        "version": settings.APP_VERSION,
        "frontend_url": settings.FRONTEND_URL
    }


# Register Routers

app.include_router(
    search_router
)

app.include_router(
    results_router
)

app.include_router(
    history_router
)

app.include_router(
    export_router
)
