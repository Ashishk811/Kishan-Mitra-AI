from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api.upload import router as upload_router
from api.chat import router as chat_router
from api.health import router as health_router

from database.collections import create_collection

app = FastAPI(
    title="Kishan Mitra AI",
    description="Agriculture RAG Assistant",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Create Qdrant Collection
@app.on_event("startup")
def startup():

    create_collection()

# Routers
app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(health_router)

# Static Files
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

@app.get("/")
def home():

    return {

        "application": "Kishan Mitra AI",

        "status": "Running"

    }