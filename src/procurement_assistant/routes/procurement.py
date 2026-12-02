from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from ..dependencies import get_db
from ..database.models import ProcurementRequest,ProcurementItem
from ..schemas.procurement import ProcurementRequestCreate

router=APIRouter(prefix="/procurement-requests",tags=["Procurement"])


@router.post("/")
def create_procurement_request(request:ProcurementRequestCreate,db:Session=Depends(get_db)):
    db_request=ProcurementRequest(
        user_id=1,
        department_id=request.department_id,
        vendor_id=request.vendor_id,
        business_justification=request.business_justification,
        delivery_timeline=request.delivery_timeline
    )

    for item in request.items:
        db_item=ProcurementItem(
            item_name=item.item_name,
            quantity=item.quantity,
            unit_price=item.unit_price
        )
        db_request.items.append(db_item)

    db.add(db_request)
    db.commit()
    db.refresh(db_request)

    return {
        "id":db_request.id,
        "business_justification":db_request.business_justification,
        "delivery_timeline":db_request.delivery_timeline,
        "department_id":db_request.department_id,
        "vendor_id":db_request.vendor_id,
        "status":db_request.status,
        "items":[
            {
                "id":item.id,
                "item_name":item.item_name,
                "quantity":item.quantity,
                "unit_price":item.unit_price
            }
            for item in db_request.items
        ]
    }


@router.get("/")
def get_procurement_requests(db:Session=Depends(get_db)):
    requests=db.query(ProcurementRequest).all()

    return [
        {
            "id":request.id,
            "business_justification":request.business_justification,
            "delivery_timeline":request.delivery_timeline,
            "department_id":request.department_id,
            "vendor_id":request.vendor_id,
            "status":request.status,
            "created_at":request.created_at,
            "items":[
                {
                    "id":item.id,
                    "item_name":item.item_name,
                    "quantity":item.quantity,
                    "unit_price":item.unit_price
                }
                for item in request.items
            ]
        }
        for request in requests
    ]


@router.get("/{request_id}")
def get_procurement_request(request_id:int,db:Session=Depends(get_db)):
    request=db.query(ProcurementRequest).filter(
        ProcurementRequest.id==request_id
    ).first()

    if not request:
        raise HTTPException(status_code=404,detail="Procurement request not found")

    return {
        "id":request.id,
        "business_justification":request.business_justification,
        "delivery_timeline":request.delivery_timeline,
        "department_id":request.department_id,
        "vendor_id":request.vendor_id,
        "status":request.status,
        "created_at":request.created_at,
        "items":[
            {
                "id":item.id,
                "item_name":item.item_name,
                "quantity":item.quantity,
                "unit_price":item.unit_price
            }
            for item in request.items
        ]
    }


@router.put("/{request_id}")
def update_procurement_request(
    request_id:int,
    request:ProcurementRequestCreate,
    db:Session=Depends(get_db)
):
    db_request=db.query(ProcurementRequest).filter(
        ProcurementRequest.id==request_id
    ).first()

    if not db_request:
        raise HTTPException(status_code=404,detail="Procurement request not found")

    db_request.department_id=request.department_id
    db_request.vendor_id=request.vendor_id
    db_request.business_justification=request.business_justification
    db_request.delivery_timeline=request.delivery_timeline

    db.query(ProcurementItem).filter(
        ProcurementItem.request_id==request_id
    ).delete()

    for item in request.items:
        db_item=ProcurementItem(
            request_id=request_id,
            item_name=item.item_name,
            quantity=item.quantity,
            unit_price=item.unit_price
        )
        db.add(db_item)

    db.commit()
    db.refresh(db_request)

    return {
        "message":"Procurement request updated successfully",
        "id":db_request.id
    }


@router.delete("/{request_id}")
def delete_procurement_request(request_id:int,db:Session=Depends(get_db)):
    request=db.query(ProcurementRequest).filter(
        ProcurementRequest.id==request_id
    ).first()

    if not request:
        raise HTTPException(status_code=404,detail="Procurement request not found")

    db.delete(request)
    db.commit()

    return {
        "message":"Procurement request deleted successfully",
        "id":request_id
    }