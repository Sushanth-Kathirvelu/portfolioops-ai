
from fastapi import APIRouter, HTTPException, Query

from app.services.invoice_service import (
    get_all_invoices,
    get_overdue_invoices,
    get_total_outstanding
)

router = APIRouter(
    prefix="/invoices",
    tags=["Invoices"]
)


@router.get("/")
def list_invoices(company: str | None = None):
    return get_all_invoices(company)


@router.get("/overdue")
def list_overdue_invoices(
    company: str | None = None,
    min_days_overdue: int = Query(default=1, ge=1)
):
    return get_overdue_invoices(company, min_days_overdue)


@router.get("/outstanding")
def outstanding_balance(company: str | None = None):
    return {
        "company": company or "All companies",
        "total_outstanding": get_total_outstanding(company)
    }
