@echo off
echo 🔄 إعادة تشغيل الخادم مع التحسينات الجديدة...
echo.

echo ⏹️ إيقاف العمليات القديمة...
taskkill /f /im python.exe 2>nul
timeout /t 2 >nul

echo 🚀 تشغيل الخادم المحسن...
python main_final.py

pause
