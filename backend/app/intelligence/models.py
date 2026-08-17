from sqlalchemy import Column, Date, Integer, String, Text
from sqlalchemy.sql import func
from sqlalchemy import DateTime

from app.database.database import Base


class IdentityProfile(Base):
    __tablename__ = "identity_profiles"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(200), nullable=True, index=True)
    username = Column(String(100), nullable=True, index=True)
    email = Column(String(255), nullable=True, index=True)
    phone = Column(String(50), nullable=True)

    alias = Column(String(200), nullable=True)

    date_of_birth = Column(Date, nullable=True)

    occupation = Column(String(200), nullable=True)
    employer = Column(String(200), nullable=True)
    education = Column(String(500), nullable=True)

    public_biography = Column(Text, nullable=True)

    digital_identity_score = Column(Integer, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )