from sqlalchemy import Column, Integer, String, Boolean
from .database import Base

# Task model
class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
    category = Column(String, default="daily")  # "daily" or "learning"

# Message model
class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    sender_role = Column(String)  # admin, instructor, guest
    content = Column(String)
