from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # العلاقة مع الرسائل المرسلة
    sent_messages = relationship("Message", back_populates="sender", foreign_keys="Message.sender_id")
    # العلاقة مع الرسائل المستلمة
    received_messages = relationship("Message", back_populates="recipient", foreign_keys="Message.recipient_id")

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text)
    sender_id = Column(Integer, ForeignKey("users.id"))
    recipient_id = Column(Integer, ForeignKey("users.id"))
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # العلاقة مع المرسل
    sender = relationship("User", back_populates="sent_messages", foreign_keys=[sender_id])
    # العلاقة مع المستلم
    recipient = relationship("User", back_populates="received_messages", foreign_keys=[recipient_id])