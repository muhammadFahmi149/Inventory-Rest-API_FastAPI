from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.crud.category import create_category, get_categories, get_category,update_category,delete_category
from app.schemas.category import CategoryCreate,CategoryUpdate,CategoryResponse
from app.utils.exceptions import raise_not_found

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

#get all
@router.get("/",response_model=list[CategoryResponse],status_code=status.HTTP_200_OK)
def read_categories(db: Session = Depends(get_db)):
    return get_categories(db)

#get by id
@router.get("/{category_id}",response_model=CategoryResponse,status_code=status.HTTP_200_OK)
def read_category(category_id: int,db: Session = Depends(get_db)):
    category = get_category(db, category_id)

    if category is None:
        raise_not_found("Category")

    return category

#post
@router.post("/",response_model=CategoryResponse,status_code=status.HTTP_201_CREATED)
def create_new_category(category: CategoryCreate,db: Session = Depends(get_db)):
    return create_category(
        db,
        category
    )

#put
@router.put("/{category_id}",response_model=CategoryResponse,status_code=status.HTTP_200_OK)
def update_existing_category(category_id: int,category: CategoryUpdate,db: Session = Depends(get_db)):
    updated = update_category(db,category_id,category)

    if updated is None:
        raise_not_found("Category")

    return updated

#delete
@router.delete("/{category_id}",status_code=status.HTTP_200_OK)
def remove_category(category_id: int,db: Session = Depends(get_db)):
    deleted = delete_category(db,category_id)

    if deleted is None:
        raise_not_found("Category")

    return {
        "success": True,
        "message": "Category deleted successfully"
    }