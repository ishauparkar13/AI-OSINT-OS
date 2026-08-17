from sqlalchemy.orm import Session

from app.intelligence.models import IdentityProfile
from app.intelligence.schemas import IdentityProfileCreate


def create_identity_profile(
    db: Session,
    profile_data: IdentityProfileCreate,
) -> IdentityProfile:
    profile = IdentityProfile(**profile_data.model_dump())

    db.add(profile)
    db.commit()
    db.refresh(profile)

    return profile


def get_identity_profile(
    db: Session,
    profile_id: int,
) -> IdentityProfile | None:
    return (
        db.query(IdentityProfile)
        .filter(IdentityProfile.id == profile_id)
        .first()
    )