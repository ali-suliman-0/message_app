import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import users, messages, auth
from app.database.database import engine, Base

# إنشاء جداول قاعدة البيانات
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Messages App API",
    description="API لتطبيق الرسائل",
    version="1.0.0"
)

# إعداد CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # يمكن تعديلها للإنتاج لتكون أكثر أماناً
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# تضمين الراوترز
app.include_router(auth.router, prefix="/api", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(messages.router, prefix="/api/messages", tags=["Messages"])

@app.get("/")
async def root():
    return {"message": "مرحباً بك في API تطبيق الرسائل"}

# للتشغيل في بيئة الاستضافة
if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)