#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اختبار نظام الإغلاق اليومي مع ترحيل الطلبات غير المكتملة
"""

import requests
import json
from datetime import datetime, date

def test_carried_over_orders():
    """اختبار ترحيل الطلبات غير المكتملة"""
    print("🧪 اختبار ترحيل الطلبات غير المكتملة")
    print("الطلبات المرحلة يجب أن تظهر في الواجهة")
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
    
    # 2. جلب الطلبات الحالية
    print("\n2️⃣ جلب الطلبات الحالية...")
    try:
        response = requests.get(f"{base_url}/api/orders")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                orders = data.get('orders', [])
                print(f"✅ عدد الطلبات الحالية: {len(orders)}")
                
                # تصنيف الطلبات
                completed_orders = [order for order in orders if order['status'] == 'delivered']
                paid_incomplete_orders = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] > 0]
                unpaid_incomplete_orders = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] == 0]
                
                print(f"   - الطلبات المكتملة: {len(completed_orders)}")
                print(f"   - الطلبات المدفوعة غير المكتملة: {len(paid_incomplete_orders)}")
                print(f"   - الطلبات غير المدفوعة: {len(unpaid_incomplete_orders)}")
                
                for order in orders:
                    status_icon = "✅" if order['status'] == 'delivered' else "⏳"
                    payment_icon = "💰" if order['down_payment'] > 0 else "💳"
                    print(f"   {status_icon}{payment_icon} {order['order_id']}: {order['customer_name']} - {order['status']} - ${order['down_payment']}")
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
        "notes": "اختبار ترحيل الطلبات غير المكتملة",
        "created_by": "نظام الاختبار"
    }
    
    try:
        response = requests.post(f"{base_url}/api/daily-closure/create", json=closure_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ {data['message']}")
            print(f"   - الطلبات المكتملة (أُرشف): {data['completed_orders']}")
            print(f"   - الطلبات المدفوعة غير المكتملة (قُفلت ماليًا): {data['paid_incomplete_orders']}")
            print(f"   - الطلبات غير المدفوعة (بقيت في الواجهة): {data['unpaid_incomplete_orders']}")
            print(f"   - إجمالي الطلبات المرحلة: {data.get('carried_over_orders', 0)}")
            print(f"   - إجمالي المدفوعات المستلمة: {data.get('total_daily_payments', 0)}")
            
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
                
                # تصنيف الطلبات
                completed_orders = [order for order in orders if order['status'] == 'delivered']
                paid_incomplete_orders = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] > 0]
                unpaid_incomplete_orders = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] == 0]
                
                print(f"   - الطلبات المكتملة: {len(completed_orders)} (يجب أن تكون 0)")
                print(f"   - الطلبات المدفوعة غير المكتملة: {len(paid_incomplete_orders)} (يجب أن تظهر - مرحلة)")
                print(f"   - الطلبات غير المدفوعة: {len(unpaid_incomplete_orders)} (يجب أن تظهر - مرحلة)")
                
                if len(completed_orders) == 0:
                    print("✅ تم حذف جميع الطلبات المكتملة من الواجهة")
                else:
                    print("⚠️ لا تزال هناك طلبات مكتملة في الواجهة!")
                
                total_carried_over = len(paid_incomplete_orders) + len(unpaid_incomplete_orders)
                if total_carried_over > 0:
                    print(f"✅ تم ترحيل {total_carried_over} طلب غير مكتمل إلى الواجهة للمتابعة")
                    for order in orders:
                        if order['status'] != 'delivered':
                            payment_icon = "💰" if order['down_payment'] > 0 else "💳"
                            print(f"   🔄{payment_icon} {order['order_id']}: {order['customer_name']} - {order['status']} - ${order['down_payment']}")
                else:
                    print("⚠️ لا توجد طلبات مرحلة في الواجهة!")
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
            print(f"   - الطلبات المرحلة في الأرشيف: {len(data['carried_over_orders'])}")
            print(f"   - الإشعارات: {len(data['notifications'])}")
            
            if data['notifications']:
                print("   - تفاصيل الإشعارات:")
                for notif in data['notifications']:
                    print(f"     * {notif['type']}: {notif['message']}")
        else:
            print(f"❌ خطأ في جلب الأرشيف: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في جلب الأرشيف: {e}")
    
    print("\n" + "=" * 60)
    print("✅ انتهى اختبار ترحيل الطلبات غير المكتملة")
    print("📋 ملخص النظام المحدث:")
    print("   - الطلبات المكتملة: تُحذف من الواجهة وتُحفظ في الأرشيف")
    print("   - الطلبات المدفوعة غير المكتملة: تُقفل ماليًا وتُظهر في الواجهة للمتابعة")
    print("   - الطلبات غير المدفوعة: تبقى في الواجهة وتُظهر للمتابعة")
    print("   - جميع الطلبات المرحلة تظهر في الواجهة الرئيسية")

if __name__ == "__main__":
    test_carried_over_orders()
