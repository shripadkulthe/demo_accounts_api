from fastapi import FastAPI
from .accounts_api.accounts_routes import router as accounts_router

app = FastAPI()

app.include_router(accounts_router, prefix="/accounts", tags=["Accounts"])

@app.get("/")
def root():
    return {"message": "Accounts API is running successfully!"}