"""Kay - FastAPI application with Vercel Web Analytics integration."""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(
    title="Kay",
    description="FastAPI application with Vercel Web Analytics",
    version="0.1.0",
)


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "message": "Service is running"}


@app.get("/api/info")
async def app_info():
    """Application information endpoint."""
    return {
        "name": "Kay",
        "version": "0.1.0",
        "analytics": "Vercel Web Analytics enabled",
    }


# Mount static files for the frontend
if os.path.exists("dist"):
    app.mount("/", StaticFiles(directory="dist", html=True), name="static")


@app.get("/")
async def root():
    """Serve the frontend application."""
    if os.path.exists("dist/index.html"):
        return FileResponse("dist/index.html")
    return {"message": "Frontend not built. Run: npm run build"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
