from datetime import datetime, timezone
from sqlalchemy.orm import Mapped, mapped_column
from core.setting import Base, id_type, OrderStatus
from sqlalchemy import ForeignKey, text
from models.drivers import DriverOrm
from models.users import UsersOrm

class OrdersOrm(Base):
    __tablename__ = "orders"

    id: Mapped[id_type]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    driver_id: Mapped[int] = mapped_column(ForeignKey("drivers.id"))
    location: Mapped[str]
    date: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc), nullable=False)
    completed_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc), nullable=True)
    status: Mapped[OrderStatus] = mapped_column(default=OrderStatus.waiting)