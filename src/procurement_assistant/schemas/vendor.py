from pydantic import BaseModel

class VendorCreate(BaseModel):
    name:str
    category:str
    is_approved:bool=False

class VendorResponse(BaseModel):
    id:int
    name:str
    category:str
    is_approved:bool

    class Config:
        from_attributes=True