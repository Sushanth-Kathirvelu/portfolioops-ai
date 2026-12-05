from datetime import date
from decimal import Decimal

from app.database import SessionLocal
from app.models.invoice import Invoice, InvoiceStatus


def seed_invoices():
    db = SessionLocal()

    try:
        invoices = [
            Invoice(
                invoice_id="INV-1001",
                company="Havenside",
                customer="ABC Technologies",
                invoice_date=date(2026, 10, 1),
                due_date=date(2026, 10, 31),
                amount=Decimal("20000.00"),
                amount_paid=Decimal("7500.00"),
                status=InvoiceStatus.PARTIALLY_PAID
            ),
            Invoice(
                invoice_id="INV-1002",
                company="Oakwell",
                customer="Global Systems",
                invoice_date=date(2026, 11, 1),
                due_date=date(2026, 11, 20),
                amount=Decimal("8000.00"),
                amount_paid=Decimal("3000.00"),
                status=InvoiceStatus.PARTIALLY_PAID
            ),
            Invoice(
                invoice_id="INV-1003",
                company="Havenside",
                customer="Northstar Ltd",
                invoice_date=date(2026, 11, 5),
                due_date=date(2026, 12, 15),
                amount=Decimal("15000.00"),
                amount_paid=Decimal("0.00"),
                status=InvoiceStatus.UNPAID
            )
        ]

        db.add_all(invoices)
        db.commit()

        print(f"Successfully inserted {len(invoices)} invoices.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_invoices()