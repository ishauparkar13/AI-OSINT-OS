from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.intelligence.schemas import (
    IdentityProfileCreate,
    IdentityProfileResponse,
)

from app.intelligence.service import (
    create_profile,
    get_profile,
)

from app.intelligence.relationship_schemas import (
    IdentityRelationshipCreate,
    IdentityRelationshipResponse,
)

from app.intelligence.relationship_service import (
    add_relationship,
    list_relationships,
)


router = APIRouter(
    prefix="/identity",
    tags=["Identity Intelligence"],
)


# ============================================================
# IDENTITY PROFILE
# ============================================================

@router.post(
    "/profiles",
    response_model=IdentityProfileResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_identity(
    profile_data: IdentityProfileCreate,
    db: Session = Depends(get_db),
):
    return create_profile(
        db=db,
        profile_data=profile_data,
    )


@router.get(
    "/profiles/{profile_id}",
    response_model=IdentityProfileResponse,
)
def get_identity(
    profile_id: int,
    db: Session = Depends(get_db),
):
    profile = get_profile(
        db=db,
        profile_id=profile_id,
    )

    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Identity profile not found",
        )

    return profile


# ============================================================
# IDENTITY RELATIONSHIPS
# ============================================================

@router.post(
    "/profiles/{profile_id}/relationships",
    response_model=IdentityRelationshipResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_identity_relationship(
    profile_id: int,
    relationship_data: IdentityRelationshipCreate,
    db: Session = Depends(get_db),
):
    # Check that the identity profile exists
    profile = get_profile(
        db=db,
        profile_id=profile_id,
    )

    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Identity profile not found",
        )

    # Make sure the URL profile ID matches the request body
    if relationship_data.identity_profile_id != profile_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="identity_profile_id does not match profile_id",
        )

    return add_relationship(
        db=db,
        relationship_data=relationship_data,
    )


@router.get(
    "/profiles/{profile_id}/relationships",
    response_model=list[IdentityRelationshipResponse],
)
def get_identity_relationships(
    profile_id: int,
    db: Session = Depends(get_db),
):
    # Check that the identity profile exists
    profile = get_profile(
        db=db,
        profile_id=profile_id,
    )

    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Identity profile not found",
        )

    return list_relationships(
        db=db,
        identity_profile_id=profile_id,
    )