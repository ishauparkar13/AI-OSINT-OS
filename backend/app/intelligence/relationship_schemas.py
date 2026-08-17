from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class IdentityRelationshipCreate(BaseModel):
    identity_profile_id: int
    related_name: str = Field(min_length=1, max_length=200)
    relationship_type: str = Field(min_length=1, max_length=100)
    description: str | None = None
    source: str | None = Field(default=None, max_length=500)
    confidence_score: int | None = Field(
        default=None,
        ge=0,
        le=100,
    )


class IdentityRelationshipResponse(IdentityRelationshipCreate):
    id: int
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)