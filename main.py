from fastapi import FastAPI
from routes.auth import router as auth_router
from routes.analyze import router as analyze_router

# app = FastAPI(title="Trade Opportunities API")
app = FastAPI(title="Trade Opportunities API", debug=True)

app.include_router(auth_router)
app.include_router(analyze_router)



