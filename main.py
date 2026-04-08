from fastapi import FastAPI
from Products import models
from database import engine
from Users.urls import router as users_router
from Products.urls import router as products_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Online Shop API",
    description="Abbos tomonidan yaratilgan FastAPI do'kon loyihasi",
    version="2.0.0"
)

app.include_router(users_router)
app.include_router(products_router)

@app.get('/')
async def index():
    return {
        'status': 'Online Shop API is running',
        'owner': 'Abbos',
        'documentation': '/docs'
    }
