from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.crud.supplier import create_supplier, get_suppliers, get_supplier, update_supplier, delete_supplier
from app.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierResponse
from app.utils.exceptions import raise_not_found

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"]
)

#get all
@router.get("/",response_model=list[SupplierResponse],status_code=status.HTTP_200_OK)
def read_suppliers(db: Session = Depends(get_db)):
    return get_suppliers(db)

#get by id
@router.get("/{supplier_id}",response_model=SupplierResponse,status_code=status.HTTP_200_OK)
def read_supplier(supplier_id: int,db: Session = Depends(get_db)):
    supplier = get_supplier(db, supplier_id)

    if supplier is None:
        raise_not_found("Supplier")

    return supplier

#post
@router.post("/",response_model=SupplierResponse,status_code=status.HTTP_201_CREATED)
def create_new_supplier(supplier: SupplierCreate,db: Session = Depends(get_db)):
    return create_supplier(
        db,
        supplier
    )

#put
@router.put("/{supplier_id}",response_model=SupplierResponse,status_code=status.HTTP_200_OK)
def update_existing_supplier(supplier_id: int,supplier: SupplierUpdate,db: Session = Depends(get_db)):
    updated = update_supplier(db,supplier_id,supplier)

    if updated is None:
        raise_not_found("Supplier")

    return updated

#delete
@router.delete("/{supplier_id}",status_code=status.HTTP_200_OK)
def remove_supplier(supplier_id: int,db: Session = Depends(get_db)):
    deleted = delete_supplier(db,supplier_id)

    if deleted is None:
        raise_not_found("Supplier")

    return {
        "success": True,
        "message": "Supplier deleted successfully"
    }