from fastapi import FastAPI

from .routes.approvals import router as approval_router
from .routes.compliance import router as compliance_router
from .routes.departments import router as department_router
from .routes.items import router as item_router
from .routes.procurement import router as procurement_router
from .routes.procurement_summary import router as procurement_summary_router
from .routes.users import router as user_router
from .routes.vendors import router as vendor_router

app = FastAPI(title="Procurement Assistant API")

for router in (
    procurement_router,
    department_router,
    user_router,
    approval_router,
    vendor_router,
    item_router,
    compliance_router,
    procurement_summary_router,
):
    app.include_router(router)


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
