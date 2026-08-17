from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Product
from app.db.schemas import ProductCreate, ProductRead

router = APIRouter()

@router.post("/products", response_model=ProductRead)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    # твоя очередь: создать объект Product из product,
    # добавить в db, закоммитить, обновить (db.refresh), вернуть
    ...