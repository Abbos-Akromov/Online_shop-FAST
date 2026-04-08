from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter(prefix='/products', tags=['Products'])

@router.get('/')
async def get_products(category_id: int = None, db: Session = Depends(get_db)):
    return {"message": "Barcha mahsulotlar ro'yxati"}

@router.get('/{product_id}')
async def get_product_detail(product_id: int, db: Session = Depends(get_db)):
    return {"message": f"Mahsulot ID: {product_id} tafsilotlari"}
