from fastapi import FastAPI, Query
from api.guitar import router as guitar_router
from api.scales import router as scales_router

app = FastAPI()
app.include_router(guitar_router)
app.include_router(scales_router)

@app.get("/health")
def health():
    return {"status":"ok"}

















