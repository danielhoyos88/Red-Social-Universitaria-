from sqlalchemy import Column, Integer, String, DateTime, JSON
from datetime import datetime
from app.config.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    university = Column(String)
    career = Column(String)
    semester = Column(Integer)
    bio = Column(String)
    interests = Column(JSON)  # Lista de intereses
    hobbies = Column(JSON)    # Lista de hobbies
    profile_picture = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = Column(Integer, default=1)
