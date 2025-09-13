#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اختبار نظام الإغلاق اليومي المتقدم
"""

import requests
import json
from datetime import datetime, date

def test_advanced_daily_closure():
    """اختبار نظام الإغلاق اليومي المتقدم"""
    print("🧪 اختبار نظام الإغلاق اليومي المتقدم")
    print("=" * 50)
    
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
    
    # 2. جلب الطلبات الحالية
    print("\n2️⃣ جلب الطلبات الحالية...")
    try:
        response = requests.get(f"{base_url}/api/orders")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                orders = data.get('orders', [])
                print(f"✅ عدد الطلبات الحالية: {len(orders)}")
                for order in orders:
                    print(f"   - {order['order_id']}: {order['customer_name']} - {order['status']}")
            else:
                print(f"❌ خطأ في جلب الطلبات: {data.get('message', 'Unknown error')}")
        else:
            print(f"❌ خطأ في جلب الطلبات: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في جلب الطلبات: {e}")
    
    # 3. إنشاء إغلاق يومي
    print("\n3️⃣ إنشاء إغلاق يومي...")
    today = date.today().strftime("%Y-%m-%d")
    
    closure_data = {
        "closure_date": today,
        "notes": "اختبار الإغلاق اليومي المتقدم",
        "created_by": "نظام الاختبار"
    }
    
    try:
        response = requests.post(f"{base_url}/api/daily-closure/create", json=closure_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ {data['message']}")
            print(f"   - الطلبات المكتملة: {data['completed_orders']}")
            print(f"   - الطلبات المرحلة: {data['carried_over_orders']}")
            print(f"   - إجمالي الإيرادات: {data['total_revenue']}")
            print(f"   - الربح التقديري: {data['estimated_profit']}")
            
            closure_id = data['closure_id']
        else:
            print(f"❌ خطأ في إنشاء الإغلاق: {response.status_code}")
            print(f"   {response.text}")
            return
    except Exception as e:
        print(f"❌ خطأ في إنشاء الإغلاق: {e}")
        return
    
    # 4. فحص الطلبات بعد الإغلاق
    print("\n4️⃣ فحص الطلبات بعد الإغلاق...")
    try:
        response = requests.get(f"{base_url}/api/orders")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                orders = data.get('orders', [])
                print(f"✅ عدد الطلبات بعد الإغلاق: {len(orders)}")
                if len(orders) == 0:
                    print("✅ تم تصفير جميع الطلبات من الواجهة الرئيسية")
                else:
                    print("⚠️ لا تزال هناك طلبات في الواجهة الرئيسية:")
                    for order in orders:
                        print(f"   - {order['order_id']}: {order['customer_name']} - {order['status']}")
            else:
                print(f"❌ خطأ في جلب الطلبات: {data.get('message', 'Unknown error')}")
        else:
            print(f"❌ خطأ في جلب الطلبات: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في جلب الطلبات: {e}")
    
    # 5. فحص الأرشيف
    print("\n5️⃣ فحص أرشيف الإغلاق...")
    try:
        response = requests.get(f"{base_url}/api/daily-closure/archive/{closure_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ تاريخ الإغلاق: {data['closure_date']}")
            print(f"   - الطلبات المكتملة في الأرشيف: {len(data['completed_orders'])}")
            print(f"   - الطلبات المرحلة: {len(data['carried_over_orders'])}")
            print(f"   - الإشعارات: {len(data['notifications'])}")
            
            if data['notifications']:
                print("   - تفاصيل الإشعارات:")
                for notif in data['notifications']:
                    print(f"     * {notif['type']}: {notif['message']}")
        else:
            print(f"❌ خطأ في جلب الأرشيف: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في جلب الأرشيف: {e}")
    
    # 6. فحص قائمة الإغلاقات
    print("\n6️⃣ فحص قائمة الإغلاقات...")
    try:
        response = requests.get(f"{base_url}/api/daily-closure/list")
        if response.status_code == 200:
            closures = response.json()
            print(f"✅ عدد الإغلاقات: {len(closures)}")
            for closure in closures:
                print(f"   - {closure['closure_date']}: {closure['total_orders']} طلب - {closure['total_revenue']} ريال")
        else:
            print(f"❌ خطأ في جلب قائمة الإغلاقات: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في جلب قائمة الإغلاقات: {e}")
    
    print("\n" + "=" * 50)
    print("✅ انتهى اختبار نظام الإغلاق اليومي المتقدم")

if __name__ == "__main__":
    test_advanced_daily_closure()
