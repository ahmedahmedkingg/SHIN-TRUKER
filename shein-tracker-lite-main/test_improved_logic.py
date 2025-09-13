#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اختبار المنطق المحسن للإغلاق اليومي
"""

import requests
import json
from datetime import datetime, date

def test_improved_logic():
    """اختبار المنطق المحسن للإغلاق اليومي"""
    print("🧪 اختبار المنطق المحسن للإغلاق اليومي")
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
    
    # 2. إنشاء طلبات تجريبية لاختبار المنطق
    print("\n2️⃣ إنشاء طلبات تجريبية...")
    test_orders = [
        {
            "customer_name": "أحمد محمد",
            "phone_number": "0501234567",
            "city": "الرياض",
            "cart_value_usd": 100.0,
            "shipping_cost": 20.0,
            "total_cost": 120.0,
            "down_payment": 120.0,  # مدفوع بالكامل
            "remaining_amount": 0.0,
            "status": "processing",
            "notes": "طلب مدفوع بالكامل"
        },
        {
            "customer_name": "فاطمة علي",
            "phone_number": "0501234568",
            "city": "جدة",
            "cart_value_usd": 200.0,
            "shipping_cost": 30.0,
            "total_cost": 230.0,
            "down_payment": 100.0,  # مدفوع جزئياً
            "remaining_amount": 130.0,
            "status": "pending",
            "notes": "طلب مدفوع جزئياً"
        },
        {
            "customer_name": "محمد سالم",
            "phone_number": "0501234569",
            "city": "الدمام",
            "cart_value_usd": 150.0,
            "shipping_cost": 25.0,
            "total_cost": 175.0,
            "down_payment": 0.0,  # غير مدفوع
            "remaining_amount": 175.0,
            "status": "pending",
            "notes": "طلب غير مدفوع"
        },
        {
            "customer_name": "سارة أحمد",
            "phone_number": "0501234570",
            "city": "مكة",
            "cart_value_usd": 300.0,
            "shipping_cost": 40.0,
            "total_cost": 340.0,
            "down_payment": 340.0,  # مدفوع بالكامل
            "remaining_amount": 0.0,
            "status": "delivered",  # مكتمل
            "notes": "طلب مكتمل"
        }
    ]
    
    created_orders = []
    for order in test_orders:
        try:
            response = requests.post(f"{base_url}/add-order", data=order)
            if response.status_code == 200:
                print(f"✅ تم إنشاء طلب: {order['customer_name']} - ${order['total_cost']} - دفع: ${order['down_payment']}")
                created_orders.append(order)
            else:
                print(f"❌ خطأ في إنشاء طلب: {order['customer_name']}")
        except Exception as e:
            print(f"❌ خطأ في إنشاء طلب: {e}")
    
    # 3. فحص الطلبات قبل الإغلاق
    print("\n3️⃣ فحص الطلبات قبل الإغلاق...")
    try:
        response = requests.get(f"{base_url}/api/orders")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                orders = data.get('orders', [])
                print(f"✅ عدد الطلبات قبل الإغلاق: {len(orders)}")
                
                # تصنيف الطلبات
                completed_orders = [order for order in orders if order['status'] == 'delivered']
                fully_paid_incomplete = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] >= order['total_cost']]
                partially_paid = [order for order in orders if order['status'] != 'delivered' and 0 < order['down_payment'] < order['total_cost']]
                unpaid = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] == 0]
                
                print(f"   - الطلبات المكتملة: {len(completed_orders)}")
                print(f"   - الطلبات المدفوعة بالكامل غير مكتملة: {len(fully_paid_incomplete)}")
                print(f"   - الطلبات المدفوعة جزئياً: {len(partially_paid)}")
                print(f"   - الطلبات غير المدفوعة: {len(unpaid)}")
                
                for order in orders:
                    status_icon = "✅" if order['status'] == 'delivered' else "⏳"
                    payment_icon = "💰" if order['down_payment'] >= order['total_cost'] else "💳" if order['down_payment'] > 0 else "❌"
                    print(f"   {status_icon}{payment_icon} {order['order_id']}: {order['customer_name']} - {order['status']} - ${order['down_payment']}/${order['total_cost']}")
            else:
                print(f"❌ خطأ في جلب الطلبات: {data.get('message')}")
        else:
            print(f"❌ خطأ في جلب الطلبات: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في جلب الطلبات: {e}")
    
    # 4. إنشاء إغلاق يومي
    print("\n4️⃣ إنشاء إغلاق يومي...")
    today = date.today().strftime("%Y-%m-%d")
    
    closure_data = {
        "closure_date": today,
        "notes": "اختبار المنطق المحسن للإغلاق اليومي",
        "created_by": "نظام الاختبار"
    }
    
    try:
        response = requests.post(f"{base_url}/api/daily-closure/create", json=closure_data)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✅ {data['message']}")
                print(f"   - الطلبات المكتملة (أُرشف): {data['completed_orders']}")
                print(f"   - الطلبات المدفوعة بالكامل (قُفلت ماليًا): {data['fully_paid_incomplete_orders']}")
                print(f"   - الطلبات المدفوعة جزئياً (بقيت في الواجهة): {data['partially_paid_orders']}")
                print(f"   - الطلبات غير المدفوعة (بقيت في الواجهة): {data['unpaid_incomplete_orders']}")
                print(f"   - إجمالي الطلبات المرحلة: {data['carried_over_orders']}")
                print(f"   - إجمالي الطلبات المتبقية: {data['remaining_orders']}")
                print(f"   - إجمالي المدفوعات المستلمة: {data['total_daily_payments']}")
                
                closure_id = data['closure_id']
            else:
                print(f"❌ خطأ في إنشاء الإغلاق: {data.get('message')}")
                return
        else:
            print(f"❌ خطأ في إنشاء الإغلاق: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ خطأ في إنشاء الإغلاق: {e}")
        return
    
    # 5. فحص الطلبات بعد الإغلاق
    print("\n5️⃣ فحص الطلبات بعد الإغلاق...")
    try:
        response = requests.get(f"{base_url}/api/orders")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                orders = data.get('orders', [])
                print(f"✅ عدد الطلبات بعد الإغلاق: {len(orders)}")
                
                # تصنيف الطلبات
                completed_orders = [order for order in orders if order['status'] == 'delivered']
                fully_paid_incomplete = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] >= order['total_cost']]
                partially_paid = [order for order in orders if order['status'] != 'delivered' and 0 < order['down_payment'] < order['total_cost']]
                unpaid = [order for order in orders if order['status'] != 'delivered' and order['down_payment'] == 0]
                
                print(f"   - الطلبات المكتملة: {len(completed_orders)} (يجب أن تكون 0)")
                print(f"   - الطلبات المدفوعة بالكامل غير مكتملة: {len(fully_paid_incomplete)} (يجب أن تكون 0)")
                print(f"   - الطلبات المدفوعة جزئياً: {len(partially_paid)} (يجب أن تظهر)")
                print(f"   - الطلبات غير المدفوعة: {len(unpaid)} (يجب أن تظهر)")
                
                # التحقق من المنطق
                if len(completed_orders) == 0:
                    print("✅ تم حذف جميع الطلبات المكتملة من الواجهة")
                else:
                    print("⚠️ لا تزال هناك طلبات مكتملة في الواجهة!")
                
                if len(fully_paid_incomplete) == 0:
                    print("✅ تم حذف جميع الطلبات المدفوعة بالكامل من الواجهة")
                else:
                    print("⚠️ لا تزال هناك طلبات مدفوعة بالكامل في الواجهة!")
                
                remaining_orders = len(partially_paid) + len(unpaid)
                if remaining_orders > 0:
                    print(f"✅ تم الاحتفاظ بـ {remaining_orders} طلب في الواجهة للمتابعة")
                    for order in orders:
                        if order['status'] != 'delivered':
                            payment_icon = "💳" if order['down_payment'] > 0 else "❌"
                            print(f"   🔄{payment_icon} {order['order_id']}: {order['customer_name']} - {order['status']} - ${order['down_payment']}/${order['total_cost']}")
                else:
                    print("⚠️ لا توجد طلبات متبقية في الواجهة!")
            else:
                print(f"❌ خطأ في جلب الطلبات: {data.get('message')}")
        else:
            print(f"❌ خطأ في جلب الطلبات: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في جلب الطلبات: {e}")
    
    # 6. فحص الأرشيف
    print("\n6️⃣ فحص أرشيف الإغلاق...")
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
    print("✅ انتهى اختبار المنطق المحسن")
    print("📋 ملخص المنطق الجديد:")
    print("   - الطلبات المكتملة: تُحذف من الواجهة وتُحفظ في الأرشيف")
    print("   - الطلبات المدفوعة بالكامل: تُحذف من الواجهة وتُحفظ في الأرشيف (مقفلة ماليًا)")
    print("   - الطلبات المدفوعة جزئياً: تبقى في الواجهة للمتابعة")
    print("   - الطلبات غير المدفوعة: تبقى في الواجهة للمتابعة")
    print("   - المنطق الجديد أكثر وضوحاً ومنطقية!")

if __name__ == "__main__":
    test_improved_logic()
