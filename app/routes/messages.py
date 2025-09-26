from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database.database import get_db
from app.models.models import Message, User
from app.schemas.schemas import MessageCreate, MessageResponse
from app.auth.security import get_current_active_user

router = APIRouter()

@router.post("/", response_model=MessageResponse)
def create_message(message: MessageCreate, db: Session = Depends(get_db),
                  current_user: User = Depends(get_current_active_user)):
    # التحقق من وجود المستلم
    recipient = db.query(User).filter(User.id == message.recipient_id).first()
    if not recipient:
        raise HTTPException(status_code=404, detail="المستلم غير موجود")
    
    # إنشاء رسالة جديدة
    db_message = Message(
        content=message.content,
        sender_id=current_user.id,
        recipient_id=message.recipient_id
    )
    
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    
    return db_message

@router.get("/", response_model=List[MessageResponse])
def get_messages(skip: int = 0, limit: int = 100, db: Session = Depends(get_db),
                current_user: User = Depends(get_current_active_user)):
    # الحصول على الرسائل المستلمة للمستخدم الحالي
    messages = db.query(Message).filter(
        Message.recipient_id == current_user.id
    ).offset(skip).limit(limit).all()
    
    return messages

@router.get("/sent", response_model=List[MessageResponse])
def get_sent_messages(skip: int = 0, limit: int = 100, db: Session = Depends(get_db),
                     current_user: User = Depends(get_current_active_user)):
    # الحصول على الرسائل المرسلة من المستخدم الحالي
    messages = db.query(Message).filter(
        Message.sender_id == current_user.id
    ).offset(skip).limit(limit).all()
    
    return messages

@router.get("/{message_id}", response_model=MessageResponse)
def get_message(message_id: int, db: Session = Depends(get_db),
               current_user: User = Depends(get_current_active_user)):
    # الحصول على رسالة محددة
    message = db.query(Message).filter(Message.id == message_id).first()
    
    if not message:
        raise HTTPException(status_code=404, detail="الرسالة غير موجودة")
    
    # التحقق من أن المستخدم هو المرسل أو المستلم
    if message.sender_id != current_user.id and message.recipient_id != current_user.id:
        raise HTTPException(status_code=403, detail="ليس لديك صلاحية للوصول إلى هذه الرسالة")
    
    # تحديث حالة القراءة إذا كان المستخدم هو المستلم
    if message.recipient_id == current_user.id and not message.is_read:
        message.is_read = True
        db.commit()
    
    return message

@router.delete("/{message_id}")
def delete_message(message_id: int, db: Session = Depends(get_db),
                  current_user: User = Depends(get_current_active_user)):
    # الحصول على الرسالة
    message = db.query(Message).filter(Message.id == message_id).first()
    
    if not message:
        raise HTTPException(status_code=404, detail="الرسالة غير موجودة")
    
    # التحقق من أن المستخدم هو المرسل
    if message.sender_id != current_user.id:
        raise HTTPException(status_code=403, detail="يمكن فقط لمرسل الرسالة حذفها")
    
    # حذف الرسالة
    db.delete(message)
    db.commit()
    
    return {"message": "تم حذف الرسالة بنجاح"}