from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.reports_simple import router as reports_router

app = FastAPI(title="HealthInsight AI Backend")

# CORS - MUST be before routes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(reports_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "HealthInsight AI API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
