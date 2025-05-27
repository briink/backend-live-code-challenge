from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="My API")

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Handle 404 errors"""
    return JSONResponse(status_code=404, content={"detail": "Not Found!"})

# add code here
