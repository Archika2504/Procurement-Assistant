from pydantic import BaseModel,Field

class ProcurementItemCreate(BaseModel):
    item_name:str=Field(...,min_length=1,max_length=255)
    quantity:int=Field(...,gt=0)
    estimated_cost:float=Field(...,gt=0)

class ProcurementRequestCreate(BaseModel):
    business_justification:str=Field(...,min_length=1)
    delivery_timeline:str|None=None
    department_id:int=Field(...,gt=0)
    vendor_id:int|None=None
    items:list[ProcurementItemCreate]=Field(...,min_length=1)

class ProcurementItemResponse(BaseModel):
    id:int
    item_name:str
    quantity:int
    estimated_cost:float


class ProcurementRequestResponse(BaseModel):
    id:int
    business_justification:str
    delivery_timeline:str|None
    department_id:int
    vendor_id:int|None
    status:str
    items:list[ProcurementItemResponse]

if __name__=="__main__":
    item=ProcurementItemCreate(
        item_name="Dell Latitude",
        quantity=2,
        estimated_cost=180000
    )

    request=ProcurementRequestCreate(
        business_justification="Need laptops for AI team",
        delivery_timeline="2 weeks",
        department_id=1,
        vendor_id=2,
        items=[item]
    )

    print(request.model_dump())