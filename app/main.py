from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.health import router as health_router
from app.routes.upload import router as upload_router
from app.routes.search import router as search_router
from app.routes.decode import router as decode_router
from app.routes.lifecycle import router as lifecycle_router
from app.routes.summary import router as summary_router
from app.routes.anomalies import router as anomalies_router
from app.routes.export import router as export_router


app = FastAPI(
    title="FIX Trade Log Analyzer",
    description="Backend service for analyzing FIX trade logs",
    version="0.1.0"
)

# Register routers
app.include_router(health_router, prefix="/api")
app.include_router(upload_router, prefix="/api")
app.include_router(search_router, prefix="/api")
app.include_router(decode_router, prefix="/api")
app.include_router(lifecycle_router, prefix="/api")
app.include_router(summary_router, prefix="/api")
app.include_router(anomalies_router, prefix="/api")
app.include_router(export_router, prefix="/api")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def root():
    return {
        "message": "FIX Trade Log Analyzer backend is running"
    }
