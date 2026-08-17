from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class IdentityProfileBase(BaseModel):
    full_name: str | None = Field(default=None, max_length=200)
    username: str | None = Field(default=None, max_length=100)
    email: str | None = Field(default=None, max_length=255)
    phone: str | None = Field(default=None, max_length=50)
    alias: str | None = Field(default=None, max_length=200)

    date_of_birth: date | None = None

    occupation: str | None = Field(default=None, max_length=200)
    employer: str | None = Field(default=None, max_length=200)
    education: str | None = Field(default=None, max_length=500)

    public_biography: str | None = None

    digital_identity_score: int | None = Field(
        default=None,
        ge=0,
        le=100,
    )


class IdentityProfileCreate(IdentityProfileBase):
    pass


class IdentityProfileResponse(IdentityProfileBase):
    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)