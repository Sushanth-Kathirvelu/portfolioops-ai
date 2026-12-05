
from fastapi import APIRouter, HTTPException, status, Query

from app.schemas.invoice import InvoiceCreate, InvoiceResponse

from app.schemas.invoice import PaymentUpdate

from app.services.invoice_service import (
    get_all_invoices,
    get_overdue_invoices,
    get_total_outstanding,
    create_invoice,
    get_invoice_by_id,
    update_invoice_payment,
    delete_invoice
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

@router.post(
    "/",
    response_model=InvoiceResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_invoice(invoice_data: InvoiceCreate):
    try:
        return create_invoice(invoice_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

@router.get("/{invoice_id}", response_model=InvoiceResponse)
def get_single_invoice(invoice_id: str):
    invoice = get_invoice_by_id(invoice_id)

    if invoice is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return invoice

@router.patch(
    "/{invoice_id}/payment",
    response_model=InvoiceResponse
)
def update_payment(invoice_id: str, payment: PaymentUpdate):
    try:
        invoice = update_invoice_payment(
            invoice_id,
            payment.payment_amount
        )

        if invoice is None:
            raise HTTPException(
                status_code=404,
                detail="Invoice not found"
            )

        return invoice

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@router.delete(
    "/{invoice_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_existing_invoice(invoice_id: str):
    deleted = delete_invoice(invoice_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return None