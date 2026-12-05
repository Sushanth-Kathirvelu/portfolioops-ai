from datetime import date
from decimal import Decimal
from enum import Enum

from sqlalchemy import Date, Enum as SQLAlchemyEnum
from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class InvoiceStatus(str, Enum):
    PAID = "paid"
    UNPAID = "unpaid"
    PARTIALLY_PAID = "partially_paid"


class Invoice(Base):
    __tablename__ = "invoices"

    invoice_id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    company: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    customer: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    invoice_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    due_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    amount_paid: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        default=Decimal("0.00"),
        nullable=False
    )

    status: Mapped[InvoiceStatus] = mapped_column(
        SQLAlchemyEnum(
            InvoiceStatus,
            name="invoice_status",
            values_callable=lambda enum: [item.value for item in enum]
        ),
        nullable=False
    )

    @property
    def outstanding_balance(self) -> Decimal:
        return self.amount - self.amount_paid


    @property
    def days_overdue(self) -> int:
        today = date.today()

        if self.outstanding_balance <= 0 or self.due_date >= today:
            return 0

        return (today - self.due_date).days


    @property
    def is_overdue(self) -> bool:
        return self.days_overdue > 0