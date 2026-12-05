from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.invoice import InvoiceStatus


class InvoiceCreate(BaseModel):
    invoice_id: str = Field(min_length=1, max_length=50)
    company: str = Field(min_length=1, max_length=100)
    customer: str = Field(min_length=1, max_length=150)

    invoice_date: date
    due_date: date

    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    amount_paid: Decimal = Field(
        default=Decimal("0.00"),
        ge=0,
        max_digits=12,
        decimal_places=2
    )

    status: InvoiceStatus


class InvoiceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    invoice_id: str
    company: str
    customer: str
    invoice_date: date
    due_date: date
    amount: Decimal
    amount_paid: Decimal
    status: InvoiceStatus

class PaymentUpdate(BaseModel):
    payment_amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )
