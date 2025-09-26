# تطبيق API للرسائل

هذا المشروع عبارة عن API لتطبيق رسائل مبني باستخدام Python FastAPI.

## المميزات

- تسجيل المستخدمين وتسجيل الدخول
- إرسال واستقبال الرسائل
- مصادقة المستخدمين باستخدام JWT
- إدارة الرسائل (قراءة، حذف)
- جاهز للاستضافة على منصات مثل Render أو Heroku

## متطلبات التشغيل

- Python 3.7+
- FastAPI
- SQLAlchemy
- Uvicorn
- وغيرها من المكتبات المذكورة في ملف requirements.txt

## طريقة التثبيت

1. قم بتثبيت المتطلبات:

```bash
pip install -r requirements.txt
```

2. قم بتشغيل الخادم:

```bash
uvicorn main:app --reload
```

3. افتح المتصفح على العنوان: http://localhost:8000/docs للوصول إلى واجهة Swagger UI.

## نقاط النهاية API

### المصادقة

- `POST /api/register` - تسجيل مستخدم جديد
- `POST /api/login` - تسجيل الدخول والحصول على رمز JWT

### المستخدمين

- `GET /api/users/me` - الحصول على معلومات المستخدم الحالي
- `GET /api/users/` - الحصول على قائمة المستخدمين
- `GET /api/users/{user_id}` - الحصول على معلومات مستخدم محدد

### الرسائل

- `POST /api/messages/` - إرسال رسالة جديدة
- `GET /api/messages/` - الحصول على الرسائل المستلمة
- `GET /api/messages/sent` - الحصول على الرسائل المرسلة
- `GET /api/messages/{message_id}` - الحصول على رسالة محددة
- `DELETE /api/messages/{message_id}` - حذف رسالة

## هيكل المشروع

```
messages_app_api/
├── app/
│   ├── auth/
│   │   ├── __init__.py
│   │   └── security.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── messages.py
│   │   └── users.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── schemas.py
│   └── __init__.py
├── main.py
├── requirements.txt
├── Procfile
├── runtime.txt
└── README.md
```

## استضافة المشروع

يمكن استضافة هذا المشروع على منصات مختلفة مثل Render أو Heroku. إليك الخطوات الأساسية:

### استضافة على Render

1. قم بإنشاء حساب على [Render](https://render.com/)
2. اضغط على "New" ثم اختر "Web Service"
3. قم بربط مستودع Git الخاص بك أو قم برفع المشروع مباشرة
4. قم بتعيين الإعدادات التالية:
   - **Name**: messages-app-api
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. اضغط على "Create Web Service"

### استضافة على Heroku

1. قم بتثبيت [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. قم بتسجيل الدخول إلى Heroku:
   ```bash
   heroku login
   ```
3. قم بإنشاء تطبيق Heroku:
   ```bash
   heroku create messages-app-api
   ```
4. قم برفع المشروع إلى Heroku:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku master
   ```

### ملاحظات هامة للاستضافة

- تأكد من تغيير إعدادات CORS في الإنتاج لتكون أكثر أماناً
- استخدم قاعدة بيانات خارجية مثل PostgreSQL بدلاً من SQLite للإنتاج
- قم بتخزين المفاتيح السرية في متغيرات البيئة