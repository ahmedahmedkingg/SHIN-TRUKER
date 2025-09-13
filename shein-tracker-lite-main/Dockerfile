# استخدام Python 3.11
FROM python:3.11-slim

# تعيين مجلد العمل
WORKDIR /app

# تثبيت متطلبات النظام
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# نسخ ملف المتطلبات
COPY requirements.txt .

# تثبيت متطلبات Python
RUN pip install --no-cache-dir -r requirements.txt

# نسخ ملفات المشروع
COPY . .

# إنشاء مجلدات مطلوبة
RUN mkdir -p uploads static/uploads backups

# تعيين الصلاحيات
RUN chmod +x main_final.py

# فتح البورت
EXPOSE 8000

# تشغيل التطبيق
CMD ["uvicorn", "main_final:app", "--host", "0.0.0.0", "--port", "8000"]
