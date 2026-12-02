from datetime import datetime
from sqlalchemy import Boolean,Text,String,Float,DateTime,ForeignKey
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,relationship

class Base(DeclarativeBase):
    pass

class Department(Base):
    __tablename__="departments"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100),nullable=False,unique=True)

    users:Mapped[list["User"]]=relationship(back_populates="department")
    procurement_requests:Mapped[list["ProcurementRequest"]]=relationship(back_populates="department")

class User(Base):
    __tablename__="users"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100),nullable=False)
    email:Mapped[str]=mapped_column(String(255),nullable=False,unique=True)
    department_id:Mapped[int]=mapped_column(ForeignKey("departments.id"),nullable=False)
    role:Mapped[str]=mapped_column(String(50),nullable=False)

    department:Mapped["Department"]=relationship(back_populates="users")
    procurement_requests:Mapped[list["ProcurementRequest"]]=relationship(back_populates="user")
    approvals:Mapped[list["Approval"]]=relationship(back_populates="approver")

class Vendor(Base):
    __tablename__="vendors"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(150),nullable=False,unique=True)
    category:Mapped[str]=mapped_column(String(50),nullable=False)
    is_approved:Mapped[bool]=mapped_column(Boolean,default=False,nullable=False)

    procurement_requests:Mapped[list["ProcurementRequest"]]=relationship(back_populates="vendor")

class ProcurementRequest(Base):
    __tablename__="procurement_requests"

    id:Mapped[int]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"),nullable=False)
    vendor_id:Mapped[int|None]=mapped_column(
        ForeignKey("vendors.id"),
        nullable=True
    )
    department_id:Mapped[int]=mapped_column(
        ForeignKey("departments.id"),
        nullable=False
    )

    business_justification:Mapped[str]=mapped_column(
        Text,
        nullable=False
    )

    delivery_timeline:Mapped[str|None]=mapped_column(
        String(255),
        nullable=True
    )

    # NEW
    exception_type:Mapped[str|None]=mapped_column(
        String(50),
        nullable=True
    )

    # NEW
    exception_justification:Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )

    status:Mapped[str]=mapped_column(
        String(50),
        default="submitted",
        nullable=False
    )

    created_at:Mapped[datetime]=mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    department:Mapped["Department"]=relationship(
        back_populates="procurement_requests"
    )

    approvals:Mapped[list["Approval"]]=relationship(
        back_populates="request",
        cascade="all,delete-orphan"
    )

    user:Mapped["User"]=relationship(
        back_populates="procurement_requests"
    )

    vendor:Mapped["Vendor|None"]=relationship(
        back_populates="procurement_requests"
    )

    items:Mapped[list["ProcurementItem"]]=relationship(
        back_populates="request",
        cascade="all,delete-orphan"
    )

    compliance_result:Mapped["ComplianceResult|None"]=relationship(
        back_populates="request",
        uselist=False,
        cascade="all,delete-orphan"
    )

    quotations = relationship(
        "Quotation",
        back_populates="request",
        cascade="all, delete-orphan"
    )
    
class ProcurementItem(Base):
    __tablename__="procurement_items"

    id:Mapped[int]=mapped_column(primary_key=True)
    request_id:Mapped[int]=mapped_column(ForeignKey("procurement_requests.id"),nullable=False)
    item_name:Mapped[str]=mapped_column(String(255),nullable=False)
    quantity:Mapped[int]=mapped_column(nullable=False)
    unit_price:Mapped[float]=mapped_column(Float,nullable=False)

    request:Mapped["ProcurementRequest"]=relationship(back_populates="items")

class Approval(Base):
    __tablename__="approvals"

    id:Mapped[int]=mapped_column(primary_key=True)
    request_id:Mapped[int]=mapped_column(ForeignKey("procurement_requests.id"),nullable=False)
    approver_id:Mapped[int]=mapped_column(ForeignKey("users.id"),nullable=False)
    approval_level:Mapped[str]=mapped_column(String(100),nullable=False)
    status:Mapped[str]=mapped_column(String(50),default="pending",nullable=False)
    comment:Mapped[str|None]=mapped_column(Text,nullable=True)
    approved_at:Mapped[datetime|None]=mapped_column(DateTime,nullable=True)

    request:Mapped["ProcurementRequest"]=relationship(back_populates="approvals")
    approver:Mapped["User"]=relationship(back_populates="approvals")

class ComplianceResult(Base):
    __tablename__="compliance_results"

    id:Mapped[int]=mapped_column(primary_key=True)
    request_id:Mapped[int]=mapped_column(ForeignKey("procurement_requests.id"),unique=True,nullable=False)
    status:Mapped[str]=mapped_column(String(50),nullable=False)
    violations:Mapped[str|None]=mapped_column(Text,nullable=True)
    warnings:Mapped[str|None]=mapped_column(Text,nullable=True)
    checked_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow,nullable=False)

    request:Mapped["ProcurementRequest"]=relationship(back_populates="compliance_result")



class Quotation(Base):
    __tablename__="quotations"

    id:Mapped[int]=mapped_column(primary_key=True)
    request_id:Mapped[int]=mapped_column(ForeignKey("procurement_requests.id"),nullable=False)
    vendor_id:Mapped[int]=mapped_column(ForeignKey("vendors.id"),nullable=False)
    quoted_amount:Mapped[float]=mapped_column(Float,nullable=False)
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow,nullable=False)

    request:Mapped["ProcurementRequest"]=relationship(back_populates="quotations")
    vendor:Mapped["Vendor"]=relationship()

