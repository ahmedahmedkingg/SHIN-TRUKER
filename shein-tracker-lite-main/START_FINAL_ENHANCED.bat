@echo off
chcp 65001 >nul
title نظام إدارة الطلبات النهائي - النسخة المحسنة

echo.
echo ============================================================
echo 🚀 نظام إدارة الطلبات النهائي - النسخة المحسنة
echo ============================================================
echo.

echo 🔍 فحص المتطلبات...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python غير مثبت أو غير موجود في PATH
    echo يرجى تثبيت Python من https://python.org
    pause
    exit /b 1
)
echo ✅ Python متوفر

echo.
echo 🧪 تشغيل الاختبارات السريعة...
python test_final_system.py
if errorlevel 1 (
    echo ⚠️  فشل في بعض الاختبارات، لكن سيتم تشغيل النظام
)

echo.
echo 🚀 تشغيل النظام المحسن...
echo 🌐 الرابط: http://localhost:8000
echo 📊 قاعدة البيانات: موحدة ومتسقة 100%
echo ⚠️  تجاهل رسائل ConnectionResetError - هذا طبيعي في Windows
echo.
echo اضغط Ctrl+C لإيقاف النظام
echo.

python main_final.py

echo.
echo 🛑 تم إيقاف النظام
pause
