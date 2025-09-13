# 🚀 دليل رفع النظام على Railway

## 📋 المتطلبات
- حساب GitHub
- حساب Railway (مجاني)
- ملفات المشروع

## 🔧 خطوات الرفع

### 1. إعداد GitHub
```bash
# إنشاء مستودع جديد على GitHub
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/shein-tracker.git
git push -u origin main
```

### 2. إعداد Railway
1. اذهب إلى https://railway.app
2. سجل دخول بحساب GitHub
3. اضغط "New Project"
4. اختر "Deploy from GitHub repo"
5. اختر المستودع الخاص بك

### 3. إعداد قاعدة البيانات
1. في Railway، اضغط "New" → "Database" → "PostgreSQL"
2. انتظر حتى يتم إنشاء قاعدة البيانات
3. اضغط على قاعدة البيانات
4. انسخ "DATABASE_URL" من تبويب "Variables"

### 4. إعداد متغيرات البيئة
في Railway Project → Settings → Variables:
```
DATABASE_URL=postgresql://username:password@host:port/database
USE_SQLITE=false
ENVIRONMENT=production
SECRET_KEY=your_secret_key_here
```

### 5. النشر
1. Railway سيكتشف المشروع تلقائياً
2. سيقوم ببناء المشروع
3. سيقوم بتشغيله على البورت المحدد

## 🌐 الوصول للنظام
- سيحصل المشروع على نطاق فرعي مثل: `https://your-project.railway.app`
- يمكن ربط نطاق مخصص لاحقاً

## 📊 المراقبة
- يمكن مراقبة الأداء في Railway Dashboard
- يمكن رؤية logs في تبويب "Deployments"

## 🔄 التحديثات
```bash
# عند إجراء تغييرات
git add .
git commit -m "Update system"
git push origin main
# Railway سيقوم بإعادة النشر تلقائياً
```

## 💰 التكلفة
- **مجاني**: $5 رصيد شهري (يكفي للنظام الصغير)
- **مدفوع**: عند تجاوز الرصيد المجاني

## 🛠️ استكشاف الأخطاء
- تحقق من logs في Railway
- تأكد من متغيرات البيئة
- تحقق من حالة قاعدة البيانات
