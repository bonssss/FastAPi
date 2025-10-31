from sqlalchemy import Column, String, Boolean, DateTime
from datetime import datetime
from database import Base

class Spin(Base):
    __tablename__ = "spins"

    user_id = Column(String(100), primary_key=True, index=True)
    ip_address = Column(String(50), unique=True, index=True)
    prize = Column(String(100))
    has_spun = Column(Boolean, default=False)
    spun_at = Column(DateTime, default=datetime.utcnow)
