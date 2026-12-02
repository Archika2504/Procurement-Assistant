from pydantic import BaseModel, Field


class ProcurementItemCreate(BaseModel):
    item_name: str = Field(..., min_length=1, max_length=255)
    quantity: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)


class ProcurementRequestCreate(BaseModel):
    business_justification: str = Field(..., min_length=1)
    delivery_timeline: str | None = None
    department_id: int = Field(..., gt=0)
    vendor_id: int | None = None
    items: list[ProcurementItemCreate] = Field(..., min_length=1)

    # Exception fields
    exception_type: str | None = Field(
        default=None,
        pattern="^(sole_source|emergency)$"
    )

    exception_justification: str | None = None


class ProcurementItemResponse(BaseModel):
    id: int
    item_name: str
    quantity: int
    unit_price: float


class ProcurementRequestResponse(BaseModel):
    id: int
    business_justification: str
    delivery_timeline: str | None
    department_id: int
    vendor_id: int | None

    exception_type: str | None
    exception_justification: str | None

    status: str
    items: list[ProcurementItemResponse]
