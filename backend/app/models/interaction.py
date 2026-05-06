from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from datetime import datetime
from app.config.database import Base

class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    target_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    interaction_type = Column(String)  # 'like', 'pass', 'match'
    compatibility_score = Column(Float)  # Score de IA
    created_at = Column(DateTime, default=datetime.utcnow)
    is_mutual = Column(Integer, default=0)  # 1 si hay match

class Match(Base):
    __tablename__ = "matches"
    
    id = Column(Integer, primary_key=True, index=True)
    user1_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user2_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    match_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Integer, default=1)
