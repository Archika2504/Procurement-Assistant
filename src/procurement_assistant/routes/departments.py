from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from ..dependencies import get_db
from ..database.models import Department

router=APIRouter(prefix="/departments",tags=["Departments"])


@router.post("/")
def create_department(name:str,db:Session=Depends(get_db)):
    existing=db.query(Department).filter(Department.name==name).first()

    if existing:
        raise HTTPException(status_code=400,detail="Department already exists")

    department=Department(name=name)
    db.add(department)
    db.commit()
    db.refresh(department)

    return {
        "id":department.id,
        "name":department.name
    }


@router.get("/")
def get_departments(db:Session=Depends(get_db)):
    departments=db.query(Department).all()

    return [
        {
            "id":department.id,
            "name":department.name
        }
        for department in departments
    ]


@router.get("/{department_id}")
def get_department(department_id:int,db:Session=Depends(get_db)):
    department=db.query(Department).filter(
        Department.id==department_id
    ).first()

    if not department:
        raise HTTPException(status_code=404,detail="Department not found")

    return {
        "id":department.id,
        "name":department.name
    }


@router.put("/{department_id}")
def update_department(
    department_id:int,
    name:str,
    db:Session=Depends(get_db)
):
    department=db.query(Department).filter(
        Department.id==department_id
    ).first()

    if not department:
        raise HTTPException(status_code=404,detail="Department not found")

    existing=db.query(Department).filter(
        Department.name==name,
        Department.id!=department_id
    ).first()

    if existing:
        raise HTTPException(status_code=400,detail="Department already exists")

    department.name=name
    db.commit()
    db.refresh(department)

    return {
        "id":department.id,
        "name":department.name
    }


@router.delete("/{department_id}")
def delete_department(
    department_id:int,
    db:Session=Depends(get_db)
):
    department=db.query(Department).filter(
        Department.id==department_id
    ).first()

    if not department:
        raise HTTPException(status_code=404,detail="Department not found")

    db.delete(department)
    db.commit()

    return {
        "message":"Department deleted successfully",
        "id":department_id
    }