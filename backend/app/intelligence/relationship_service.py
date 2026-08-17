from sqlalchemy.orm import Session

from app.intelligence.relationship_repository import (
    create_relationship,
    get_relationships,
)
from app.intelligence.relationship_schemas import (
    IdentityRelationshipCreate,
)


def add_relationship(
    db: Session,
    relationship_data: IdentityRelationshipCreate,
):
    return create_relationship(
        db=db,
        relationship_data=relationship_data,
    )


def list_relationships(
    db: Session,
    identity_profile_id: int,
):
    return get_relationships(
        db=db,
        identity_profile_id=identity_profile_id,
    )