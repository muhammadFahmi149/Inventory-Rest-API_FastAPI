from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.crud.item import create_item, delete_item, get_item, get_items, get_items_by_category, get_items_by_supplier, search_items, update_item
from app.schemas.item import ItemCreate, ItemDetailResponse, ItemListResponse, ItemResponse, ItemUpdate
from app.utils.exceptions import raise_not_found

router = APIRouter(
    prefix="/items",
    tags=["Items"],
)

#all
@router.get("/",response_model=list[ItemListResponse],status_code=status.HTTP_200_OK)
def read_items(db: Session = Depends(get_db)):
    return get_items(db)

#search
@router.get("/search", response_model=list[ItemListResponse], status_code=status.HTTP_200_OK)
def search_inventory_items(keyword: str = Query(..., min_length=1),db: Session = Depends(get_db)):
    return search_items(db, keyword)

#get by category
@router.get("/category/{category_id}",response_model=list[ItemListResponse],status_code=status.HTTP_200_OK)
def read_items_by_category(category_id: int,db: Session = Depends(get_db)):
    return get_items_by_category(db, category_id)

#get by supplier
@router.get("/supplier/{supplier_id}",response_model=list[ItemListResponse],status_code=status.HTTP_200_OK)
def read_items_by_supplier(supplier_id: int,db: Session = Depends(get_db)):
    return get_items_by_supplier(db, supplier_id)

#get by id
@router.get("/{item_id}",response_model=ItemDetailResponse,status_code=status.HTTP_200_OK)
def read_item(item_id: int,db: Session = Depends(get_db),):
    item = get_item(db, item_id)

    if item is None:
        raise_not_found("Item")

    return item

#post
@router.post("/",response_model=ItemResponse,status_code=status.HTTP_201_CREATED)
def create_new_item(item: ItemCreate,db: Session = Depends(get_db)):
    return create_item(db, item)

#put
@router.put("/{item_id}",response_model=ItemResponse,status_code=status.HTTP_200_OK,)
def update_existing_item(item_id: int,item: ItemUpdate,db: Session = Depends(get_db)):
    updated = update_item(db, item_id, item)

    if updated is None:
        raise_not_found("Item")

    return updated

#delete
@router.delete("/{item_id}",status_code=status.HTTP_200_OK)
def remove_item(item_id: int,db: Session = Depends(get_db),):
    deleted = delete_item(db, item_id)

    if deleted is None:
        raise_not_found("Item")

    return {
        "success": True,
        "message": "Item deleted successfully",
    }