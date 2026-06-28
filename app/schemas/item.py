from pydantic import BaseModel
from datetime import datetime
from .category import CategoryResponse
from .supplier import SupplierResponse


class ItemBase(BaseModel):
    name:str
    category_id:int
    supplier_id:int
    quantity:int
    price:float

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }

class ItemListResponse(ItemBase):
    id: int
    name:str
    quantity:int
    price:float

    model_config = {
        "from_attributes": True
    }

class ItemDetailResponse(ItemBase):
    id: int
    name:str
    quantity:int
    price:float

    category:CategoryResponse
    supplier:SupplierResponse

    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }

