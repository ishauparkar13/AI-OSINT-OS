from sqlalchemy.orm import Session

from app.intelligence.models import IdentityProfile
from app.intelligence.repository import (
    create_identity_profile,
    get_identity_profile,
)
from app.intelligence.schemas import IdentityProfileCreate


def calculate_identity_score(profile: IdentityProfile) -> int:
    """
    Calculate a transparent identity-profile completeness score.

    The score represents how complete the available profile data is.
    It does NOT represent trustworthiness, criminality, or risk.
    """

    fields = [
        profile.full_name,
        profile.username,
        profile.email,
        profile.phone,
        profile.alias,
        profile.date_of_birth,
        profile.occupation,
        profile.employer,
        profile.education,
        profile.public_biography,
    ]

    completed_fields = sum(
        1 for field in fields
        if field is not None and str(field).strip()
    )

    total_fields = len(fields)

    return round((completed_fields / total_fields) * 100)


def create_profile(
    db: Session,
    profile_data: IdentityProfileCreate,
):
    profile = create_identity_profile(
        db=db,
        profile_data=profile_data,
    )

    profile.digital_identity_score = calculate_identity_score(profile)

    db.commit()
    db.refresh(profile)

    return profile


def get_profile(
    db: Session,
    profile_id: int,
):
    profile = get_identity_profile(
        db=db,
        profile_id=profile_id,
    )

    if profile is not None:
        profile.digital_identity_score = calculate_identity_score(profile)

    return profile