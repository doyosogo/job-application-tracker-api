from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.routes import companies, applications, interviews, notes, stats

app = FastAPI(
    title="Job Application Tracker API",
    description="A realistic backend API for tracking job applications, companies, interviews, and notes.",
    version="1.0.0"
)

# Root redirect to /docs
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

# Include routers
app.include_router(companies.router)
app.include_router(applications.router)
app.include_router(interviews.router)
app.include_router(notes.router)
app.include_router(stats.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
