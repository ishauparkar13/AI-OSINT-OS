from sqlalchemy.orm import Session

from app.intelligence.relationships import IdentityRelationship
from app.intelligence.relationship_schemas import IdentityRelationshipCreate


def create_relationship(
    db: Session,
    relationship_data: IdentityRelationshipCreate,
) -> IdentityRelationship:
    relationship = IdentityRelationship(
        **relationship_data.model_dump()
    )

    db.add(relationship)
    db.commit()
    db.refresh(relationship)

    return relationship


def get_relationships(
    db: Session,
    identity_profile_id: int,
) -> list[IdentityRelationship]:
    return (
        db.query(IdentityRelationship)
        .filter(
            IdentityRelationship.identity_profile_id
            == identity_profile_id
        )
        .all()
    )