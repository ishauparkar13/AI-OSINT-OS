from sqlalchemy import Column, ForeignKey, Integer, String, Text
from sqlalchemy.sql import func
from sqlalchemy import DateTime

from app.database.database import Base


class IdentityRelationship(Base):
    __tablename__ = "identity_relationships"

    id = Column(Integer, primary_key=True, index=True)

    identity_profile_id = Column(
        Integer,
        ForeignKey("identity_profiles.id"),
        nullable=False,
        index=True,
    )

    related_name = Column(String(200), nullable=False)

    relationship_type = Column(
        String(100),
        nullable=False,
    )

    description = Column(Text, nullable=True)

    source = Column(String(500), nullable=True)

    confidence_score = Column(Integer, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )