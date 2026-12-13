from datetime import datetime, timezone
from sqlalchemy.orm import Mapped, mapped_column
from core.setting import Base, id_type, DriverStatus
from sqlalchemy import ForeignKey

class DriverOrm(Base):
    __tablename__ = "drivers"
    metadata = Base.metadata

    id: Mapped[id_type] = mapped_column(ForeignKey("users.id"))
    registration_date: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc), nullable=False)
    status: Mapped[DriverStatus] = mapped_column(default=DriverStatus.active)