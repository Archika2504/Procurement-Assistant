from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from procurement_assistant.database.connections import get_db
from procurement_assistant.database.models import Vendor
from procurement_assistant.schemas.vendor import VendorCreate,VendorResponse

router=APIRouter(prefix="/vendors",tags=["Vendors"])

@router.post("/",response_model=VendorResponse)
def create_vendor(vendor:VendorCreate,db:Session=Depends(get_db)):
    existing_vendor=db.query(Vendor).filter(Vendor.name==vendor.name).first()
    if existing_vendor:
        raise HTTPException(status_code=400,detail="Vendor already exists")

    new_vendor=Vendor(
        name=vendor.name,
        category=vendor.category,
        is_approved=vendor.is_approved
    )

    db.add(new_vendor)
    db.commit()
    db.refresh(new_vendor)
    return new_vendor

@router.get("/",response_model=list[VendorResponse])
def get_vendors(db:Session=Depends(get_db)):
    return db.query(Vendor).all()

@router.get("/{vendor_id}",response_model=VendorResponse)
def get_vendor(vendor_id:int,db:Session=Depends(get_db)):
    vendor=db.query(Vendor).filter(Vendor.id==vendor_id).first()

    if not vendor:
        raise HTTPException(status_code=404,detail="Vendor not found")

    return vendor

@router.put("/{vendor_id}",response_model=VendorResponse)
def update_vendor(vendor_id:int,vendor_data:VendorCreate,db:Session=Depends(get_db)):
    vendor=db.query(Vendor).filter(Vendor.id==vendor_id).first()

    if not vendor:
        raise HTTPException(status_code=404,detail="Vendor not found")

    vendor.name=vendor_data.name
    vendor.category=vendor_data.category
    vendor.is_approved=vendor_data.is_approved

    db.commit()
    db.refresh(vendor)
    return vendor

@router.delete("/{vendor_id}")
def delete_vendor(vendor_id:int,db:Session=Depends(get_db)):
    vendor=db.query(Vendor).filter(Vendor.id==vendor_id).first()

    if not vendor:
        raise HTTPException(status_code=404,detail="Vendor not found")

    db.delete(vendor)
    db.commit()

    return {"message":"Vendor deleted successfully"}