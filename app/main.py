from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import market

app = FastAPI(title="Gold & Silver Trading API")

# CORS (important for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(market.router)

@app.get("/")
def home():
    return {"message": "Backend Running"}

from fastapi import FastAPI
from app.routes.market import router as market_router

app = FastAPI()

app.include_router(market_router)

# from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.market import router as market_router

app = FastAPI(title="Gold & Silver Trading API")

# CORS (important for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include router
app.include_router(market_router)

@app.get("/")
def home():
    return {"message": "Backend Running"}