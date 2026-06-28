from pydantic import BaseModel

class SupplierBase(BaseModel):
    name:str
    contact_person:str
    phone:str

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(SupplierBase):
    pass    

class SupplierResponse(SupplierBase):
    id: int

    model_config = {
        "from_attributes": True
    }