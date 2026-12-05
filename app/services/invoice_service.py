from decimal import Decimal

from sqlalchemy import select, func

from app.database import SessionLocal
from app.models.invoice import Invoice, InvoiceStatus

from app.schemas.invoice import InvoiceCreate, InvoiceResponse

def get_all_invoices(company: str | None = None):
    with SessionLocal() as db:
        query = select(Invoice)

        if company:
            query = query.where(
                func.lower(Invoice.company) == company.lower()
            )

        return db.scalars(query).all()


def get_overdue_invoices(
    company: str | None = None,
    min_days_overdue: int = 1
):
    invoices = get_all_invoices(company)

    return [
        invoice for invoice in invoices
        if invoice.days_overdue >= min_days_overdue
        and invoice.is_overdue
    ]


def get_total_outstanding(company: str | None = None):
    invoices = get_all_invoices(company)

    return sum(
        (
            invoice.outstanding_balance
            for invoice in invoices
        ),
        Decimal("0.00")
    )

def create_invoice(invoice_data: InvoiceCreate):
    with SessionLocal() as db:
        existing_invoice = db.get(Invoice, invoice_data.invoice_id)

        if existing_invoice:
            raise ValueError("Invoice ID already exists")

        new_invoice = Invoice(**invoice_data.model_dump())

        try:
            db.add(new_invoice)
            db.commit()
            db.refresh(new_invoice)

            return new_invoice

        except Exception:
            db.rollback()
            raise

def get_invoice_by_id(invoice_id: str):
    with SessionLocal() as db:
        return db.get(Invoice, invoice_id)

def update_invoice_payment(invoice_id: str, payment_amount: Decimal):
    with SessionLocal() as db:
        invoice = db.get(Invoice, invoice_id)

        if invoice is None:
            return None

        outstanding = invoice.amount - invoice.amount_paid

        if payment_amount > outstanding:
            raise ValueError(
                f"Payment exceeds outstanding balance of {outstanding}"
            )

        try:
            invoice.amount_paid += payment_amount

            if invoice.amount_paid == invoice.amount:
                invoice.status = InvoiceStatus.PAID
            else:
                invoice.status = InvoiceStatus.PARTIALLY_PAID

            db.commit()
            db.refresh(invoice)

            return invoice

        except Exception:
            db.rollback()
            raise

def delete_invoice(invoice_id: str):
    with SessionLocal() as db:
        invoice = db.get(Invoice, invoice_id)

        if invoice is None:
            return False

        db.delete(invoice)
        db.commit()

        return True