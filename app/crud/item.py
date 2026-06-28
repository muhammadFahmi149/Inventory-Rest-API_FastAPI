from sqlalchemy.orm import Session
from app.models import Item
from app.schemas.item import ItemCreate, ItemUpdate

#create
def create_item(
        db:Session, 
        item:ItemCreate
    ):
    db_item = Item(
        name=item.name,
        category_id=item.category_id,
        supplier_id=item.supplier_id,
        quantity=item.quantity,
        price=item.price
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

#get all
def get_items(
        db:Session
    ):
    return db.query(Item).all()

#get by id
def get_item(
        db:Session, 
        item_id:int
    ):
    return db.query(Item).filter(Item.id == item_id).first()

#update
def update_item(
    db: Session,
    item_id: int,
    item: ItemUpdate
    ):

    db_item = get_item(db,item_id)

    if not db_item:
        return None

    db_item.name = item.name
    db_item.category_id = item.category_id
    db_item.supplier_id = item.supplier_id
    db_item.quantity = item.quantity
    db_item.price = item.price
    db.commit()
    db.refresh(db_item)
    return db_item

#delete
def delete_item(
    db: Session,
    item_id: int
    ):

    db_item = get_item(db,item_id)

    if not db_item:
        return None

    db.delete(db_item)
    db.commit()
    return db_item

#search
def search_items(
    db: Session,
    keyword: str
):
    return (
        db.query(Item)
        .filter(Item.name.ilike(f"%{keyword}%"))
        .all()
    )

#filter by category
def get_items_by_category(
    db: Session,
    category_id: int
):
    return (
        db.query(Item)
        .filter(Item.category_id == category_id)
        .all()
    )

#filter by supplier
def get_items_by_supplier(
    db: Session,
    supplier_id: int
):
    return (
        db.query(Item)
        .filter(Item.supplier_id == supplier_id)
        .all()
    )
