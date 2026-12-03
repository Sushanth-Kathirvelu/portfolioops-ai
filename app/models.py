
from datetime import date
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, computed_field


class InvoiceStatus(str, Enum):
    PAID = "paid"
    UNPAID = "unpaid"
    PARTIALLY_PAID = "partially_paid"


class Invoice(BaseModel):
    invoice_id: str
    company: str
    customer: str
    invoice_date: date
    due_date: date
    amount: Decimal
    amount_paid: Decimal = Decimal("0.00")
    status: InvoiceStatus

    @computed_field
    @property
    def outstanding_balance(self) -> Decimal:
        return self.amount - self.amount_paid

    @computed_field
    @property
    def days_overdue(self) -> int:
        today = date.today()

        if self.outstanding_balance <= 0 or self.due_date >= today:
            return 0

        return (today - self.due_date).days

    @computed_field
    @property
    def is_overdue(self) -> bool:
        return self.days_overdue > 0
