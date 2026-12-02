from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from ..dependencies import get_db
from ..database.models import User

router=APIRouter(prefix="/users",tags=["Users"])

@router.post("/")
def create_user(name:str,email:str,department_id:int,role:str,db:Session=Depends(get_db)):
    existing=db.query(User).filter(User.email==email).first()
    if existing:
        raise HTTPException(status_code=400,detail="User with this email already exists")
    user=User(name=name,email=email,department_id=department_id,role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id":user.id,"name":user.name,"email":user.email,"department_id":user.department_id,"role":user.role}

@router.get("/")
def get_users(db:Session=Depends(get_db)):
    users=db.query(User).all()
    return [
        {
            "id":user.id,
            "name":user.name,
            "email":user.email,
            "department_id":user.department_id,
            "role":user.role
        }
        for user in users
    ]

@router.get("/{user_id}")
def get_user(user_id:int,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    return {"id":user.id,"name":user.name,"email":user.email,"department_id":user.department_id,"role":user.role}

@router.put("/{user_id}")
def update_user(user_id:int,name:str,email:str,department_id:int,role:str,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    existing=db.query(User).filter(User.email==email,User.id!=user_id).first()
    if existing:
        raise HTTPException(status_code=400,detail="User with this email already exists")
    user.name=name
    user.email=email
    user.department_id=department_id
    user.role=role
    db.commit()
    db.refresh(user)
    return {"id":user.id,"name":user.name,"email":user.email,"department_id":user.department_id,"role":user.role}

@router.delete("/{user_id}")
def delete_user(user_id:int,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    db.delete(user)
    db.commit()
    return {"message":"User deleted successfully","id":user_id}