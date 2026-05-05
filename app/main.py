from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import vehicle_router
from app.models.database import engine, Base
from app.models import vehicle

app = FastAPI(
    title="VLOG - Vehicle Log System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        print(f"Warning: Could not create tables: {e}")


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(
    vehicle_router.router, prefix="/api/records", tags=["vehicle-records"]
)
