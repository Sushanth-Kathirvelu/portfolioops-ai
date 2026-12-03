from datetime import date
from decimal import Decimal

from app.models import Invoice, InvoiceStatus


# Mock invoice data
invoices = [
    Invoice(
        invoice_id="INV-1001",
        company="Havenside",
        customer="Acme Corporation",
        invoice_date=date(2026, 10, 1),
        due_date=date(2026, 10, 31),
        amount=Decimal("12500.00"),
        amount_paid=Decimal("0.00"),
        status=InvoiceStatus.UNPAID
    ),
    Invoice(
        invoice_id="INV-1002",
        company="Havenside",
        customer="Global Tech",
        invoice_date=date(2026, 11, 1),
        due_date=date(2026, 11, 20),
        amount=Decimal("8000.00"),
        amount_paid=Decimal("3000.00"),
        status=InvoiceStatus.PARTIALLY_PAID
    ),
    Invoice(
        invoice_id="INV-1003",
        company="Oakwell",
        customer="Bright Solutions",
        invoice_date=date(2026, 11, 15),
        due_date=date(2026, 12, 15),
        amount=Decimal("15000.00"),
        amount_paid=Decimal("0.00"),
        status=InvoiceStatus.UNPAID
    ),
    Invoice(
        invoice_id="INV-1004",
        company="Oakwell",
        customer="Northstar Ltd",
        invoice_date=date(2026, 9, 1),
        due_date=date(2026, 9, 30),
        amount=Decimal("5000.00"),
        amount_paid=Decimal("5000.00"),
        status=InvoiceStatus.PAID
    )
]

def get_all_invoices(company: str | None = None):
    results = invoices

    if company:
        results = [
            invoice for invoice in results
            if invoice.company.lower() == company.lower()
        ]

    return results


def get_overdue_invoices(
    company: str | None = None,
    min_days_overdue: int = 1
):
    results = get_all_invoices(company)

    return [
        invoice for invoice in results
        if invoice.days_overdue >= min_days_overdue
        and invoice.is_overdue
    ]


def get_total_outstanding(company: str | None = None):
    results = get_all_invoices(company)

    return sum(
        (invoice.outstanding_balance for invoice in results),
        Decimal("0.00")
    )
