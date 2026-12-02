from fastapi import FastAPI
from .routes.procurement import router as procurement_router
from .routes.departments import router as department_router
from .routes.users import router as user_router

app=FastAPI()

app.include_router(procurement_router)
app.include_router(department_router)
app.include_router(user_router)
from procurement_assistant.routes.approvals import router as approval_router

app.include_router(approval_router)
from .routes.vendors import router as vendor_router

app.include_router(vendor_router)

from procurement_assistant.routes.items import router as item_router

app.include_router(item_router)
from procurement_assistant.routes.compliance import router as compliance_router

app.include_router(compliance_router)

from .routes.procurement_summary import router as procurement_summary_router
app.include_router(procurement_summary_router)