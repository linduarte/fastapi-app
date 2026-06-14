from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..models.item import Item as ItemModel
from ..schemas.item import ItemCreate

router = APIRouter()


@router.get("/")
async def get_items(db: Session = Depends(get_db)):  # noqa: B008
    """Lista todos os itens"""
    return db.query(ItemModel).all()


@router.post("/", status_code=201)
async def create_item(item: ItemCreate, db: Session = Depends(get_db)):  # noqa: B008
    """Cria um novo item"""
    db_item = ItemModel(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@router.get("/{item_id}")
async def get_item(item_id: int, db: Session = Depends(get_db)):  # noqa: B008
    """Busca um item por ID"""
    item = db.query(ItemModel).filter(ItemModel.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item
