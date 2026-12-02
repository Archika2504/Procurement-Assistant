from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from procurement_assistant.database.connections import get_db
from procurement_assistant.database.models import ProcurementItem,ProcurementRequest
from procurement_assistant.schemas.procurement import ProcurementItemCreate,ProcurementItemResponse

router=APIRouter(prefix="/items",tags=["Procurement Items"])

@router.post("/{request_id}",response_model=ProcurementItemResponse)
def create_item(request_id:int,item:ProcurementItemCreate,db:Session=Depends(get_db)):
    request=db.query(ProcurementRequest).filter(ProcurementRequest.id==request_id).first()
    if not request:
        raise HTTPException(status_code=404,detail="Procurement request not found")

    new_item=ProcurementItem(
        request_id=request_id,
        item_name=item.item_name,
        quantity=item.quantity,
        unit_price=item.unit_price
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@router.get("/",response_model=list[ProcurementItemResponse])
def get_items(db:Session=Depends(get_db)):
    return db.query(ProcurementItem).all()

@router.get("/{item_id}",response_model=ProcurementItemResponse)
def get_item(item_id:int,db:Session=Depends(get_db)):
    item=db.query(ProcurementItem).filter(ProcurementItem.id==item_id).first()
    if not item:
        raise HTTPException(status_code=404,detail="Procurement item not found")
    return item

@router.put("/{item_id}",response_model=ProcurementItemResponse)
def update_item(item_id:int,item_data:ProcurementItemCreate,db:Session=Depends(get_db)):
    item=db.query(ProcurementItem).filter(ProcurementItem.id==item_id).first()
    if not item:
        raise HTTPException(status_code=404,detail="Procurement item not found")

    item.item_name=item_data.item_name
    item.quantity=item_data.quantity
    item.unit_price=item_data.unit_price

    db.commit()
    db.refresh(item)
    return item

@router.delete("/{item_id}")
def delete_item(item_id:int,db:Session=Depends(get_db)):
    item=db.query(ProcurementItem).filter(ProcurementItem.id==item_id).first()
    if not item:
        raise HTTPException(status_code=404,detail="Procurement item not found")

    db.delete(item)
    db.commit()
    return {"message":"Procurement item deleted successfully"}