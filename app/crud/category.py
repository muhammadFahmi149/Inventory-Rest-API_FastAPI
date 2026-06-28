from sqlalchemy.orm import Session
from app.models import Category
from app.schemas.category import CategoryCreate, CategoryUpdate

#create
def create_category(
        db:Session, 
        category:CategoryCreate
    ):
    db_category = Category(name = category.name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

#get all
def get_categories(
        db:Session
    ):
    return db.query(Category).all()

#get by id
def get_category(
        db:Session, 
        category_id:int
    ):
    return db.query(Category).filter(Category.id == category_id).first()

#update
def update_category(
    db: Session,
    category_id: int,
    category: CategoryUpdate
    ):

    db_category = get_category(db,category_id)

    if not db_category:
        return None

    db_category.name = category.name
    db.commit()
    db.refresh(db_category)
    return db_category

#delete
def delete_category(
    db: Session,
    category_id: int
    ):

    db_category = get_category(db,category_id)

    if not db_category:
        return None

    db.delete(db_category)
    db.commit()
    return db_category