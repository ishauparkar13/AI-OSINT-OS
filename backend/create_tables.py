from app.database.database import Base, engine
from app.models.user import User
from app.intelligence.models import IdentityProfile
from app.intelligence.relationships import IdentityRelationship
print("Creating database tables...")


Base.metadata.create_all(bind=engine)


print("Database tables created successfully!")