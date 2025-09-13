#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اختبار التحسينات الجديدة للنظام
"""

import requests
import json
from datetime import datetime, date

def test_enhanced_features():
    """اختبار التحسينات الجديدة"""
    print("🧪 اختبار التحسينات الجديدة للنظام")
    print("=" * 60)
    
    base_url = "http://localhost:8000"
    
    # 1. فحص صحة النظام
    print("1️⃣ فحص صحة النظام...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ النظام يعمل - عدد الطلبات: {data.get('orders_count', 0)}")
        else:
            print(f"❌ خطأ في النظام: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ خطأ في الاتصال: {e}")
        return
    
    # 2. اختبار البحث المتقدم
    print("\n2️⃣ اختبار البحث المتقدم...")
    try:
        # البحث النصي
        response = requests.get(f"{base_url}/api/orders?search=test")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ البحث النصي يعمل - عدد النتائج: {data.get('total', 0)}")
        
        # تصفية حسب الحالة
        response = requests.get(f"{base_url}/api/orders?status=pending")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ تصفية الحالة يعمل - عدد النتائج: {data.get('total', 0)}")
        
        # تصفية حسب حالة الدفع
        response = requests.get(f"{base_url}/api/orders?payment_status=unpaid")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ تصفية الدفع يعمل - عدد النتائج: {data.get('total', 0)}")
        
        # تصفية حسب المدينة
        response = requests.get(f"{base_url}/api/orders?city=الرياض")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ تصفية المدينة يعمل - عدد النتائج: {data.get('total', 0)}")
        
        # تصفية حسب التاريخ
        today = date.today().strftime("%Y-%m-%d")
        response = requests.get(f"{base_url}/api/orders?date_from={today}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ تصفية التاريخ يعمل - عدد النتائج: {data.get('total', 0)}")
        
    except Exception as e:
        print(f"❌ خطأ في اختبار البحث: {e}")
    
    # 3. اختبار نظام الإشعارات
    print("\n3️⃣ اختبار نظام الإشعارات...")
    try:
        response = requests.get(f"{base_url}/api/notifications")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                notifications = data.get('notifications', [])
                summary = data.get('summary', {})
                print(f"✅ نظام الإشعارات يعمل")
                print(f"   - إجمالي الإشعارات: {summary.get('total_notifications', 0)}")
                print(f"   - الطلبات المعلقة: {summary.get('pending_orders', 0)}")
                print(f"   - الطلبات غير المدفوعة: {summary.get('unpaid_orders', 0)}")
                print(f"   - الطلبات الجاهزة: {summary.get('ready_orders', 0)}")
                
                if notifications:
                    print("   - الإشعارات:")
                    for notif in notifications[:3]:  # أول 3 إشعارات
                        print(f"     * {notif['type']}: {notif['title']} - {notif['message']}")
            else:
                print(f"❌ خطأ في الإشعارات: {data.get('message', 'Unknown error')}")
        else:
            print(f"❌ خطأ في الإشعارات: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في اختبار الإشعارات: {e}")
    
    # 4. اختبار نظام النسخ الاحتياطي
    print("\n4️⃣ اختبار نظام النسخ الاحتياطي...")
    try:
        # إنشاء نسخة احتياطية
        response = requests.post(f"{base_url}/api/backup/create")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✅ إنشاء النسخة الاحتياطية: {data.get('message')}")
                print(f"   - حجم النسخة: {data.get('backup_size', 0)} بايت")
            else:
                print(f"❌ خطأ في إنشاء النسخة: {data.get('message')}")
        else:
            print(f"❌ خطأ في إنشاء النسخة: {response.status_code}")
        
        # قائمة النسخ الاحتياطية
        response = requests.get(f"{base_url}/api/backup/list")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                backups = data.get('backups', [])
                print(f"✅ قائمة النسخ الاحتياطية: {len(backups)} نسخة")
                if backups:
                    latest = backups[0]
                    print(f"   - أحدث نسخة: {latest['name']} ({latest['size']} بايت)")
            else:
                print(f"❌ خطأ في قائمة النسخ: {data.get('message')}")
        else:
            print(f"❌ خطأ في قائمة النسخ: {response.status_code}")
        
    except Exception as e:
        print(f"❌ خطأ في اختبار النسخ الاحتياطي: {e}")
    
    # 5. اختبار إحصائيات النظام
    print("\n5️⃣ اختبار إحصائيات النظام...")
    try:
        response = requests.get(f"{base_url}/api/system/stats")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data.get('stats', {})
                print(f"✅ إحصائيات النظام:")
                print(f"   - إجمالي الطلبات: {stats.get('total_orders', 0)}")
                print(f"   - إجمالي الإيرادات: ${stats.get('total_revenue', 0):.2f}")
                print(f"   - المدفوع: ${stats.get('total_paid', 0):.2f}")
                print(f"   - المتبقي: ${stats.get('total_remaining', 0):.2f}")
                print(f"   - عدد العملاء: {stats.get('total_customers', 0)}")
            else:
                print(f"❌ خطأ في الإحصائيات: {data.get('message')}")
        else:
            print(f"❌ خطأ في الإحصائيات: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في اختبار الإحصائيات: {e}")
    
    # 6. اختبار تصدير البيانات
    print("\n6️⃣ اختبار تصدير البيانات...")
    try:
        # تصدير الطلبات
        response = requests.get(f"{base_url}/api/export/orders")
        if response.status_code == 200:
            print("✅ تصدير الطلبات يعمل")
        else:
            print(f"❌ خطأ في تصدير الطلبات: {response.status_code}")
        
        # تصدير العملاء
        response = requests.get(f"{base_url}/api/export/customers")
        if response.status_code == 200:
            print("✅ تصدير العملاء يعمل")
        else:
            print(f"❌ خطأ في تصدير العملاء: {response.status_code}")
        
    except Exception as e:
        print(f"❌ خطأ في اختبار التصدير: {e}")
    
    print("\n" + "=" * 60)
    print("✅ انتهى اختبار التحسينات الجديدة")
    print("📋 ملخص التحسينات المضافة:")
    print("   - نظام البحث المتقدم مع فلاتر متعددة")
    print("   - نظام إشعارات ذكي للطلبات")
    print("   - نظام نسخ احتياطي واستعادة")
    print("   - إحصائيات مفصلة للنظام")
    print("   - تصدير البيانات بصيغ مختلفة")

if __name__ == "__main__":
    test_enhanced_features()