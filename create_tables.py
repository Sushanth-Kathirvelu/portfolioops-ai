from app.database import Base, engine
from app.models.invoice import Invoice

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")