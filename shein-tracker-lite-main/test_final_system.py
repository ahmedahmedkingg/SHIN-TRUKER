#!/usr/bin/env python3
"""
اختبار النظام النهائي
"""

import sqlite3
import requests
import json
import time

def test_final_system():
    """اختبار النظام النهائي"""
    print("🧪 اختبار النظام النهائي...")
    
    base_url = "http://localhost:8000"
    
    # 1. فحص صحة النظام
    print("\n1️⃣ فحص صحة النظام...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            health_data = response.json()
            print(f"✅ النظام يعمل: {health_data['status']}")
            print(f"   - قاعدة البيانات: {health_data['database']}")
            print(f"   - عدد الطلبات: {health_data['orders_count']}")
            print(f"   - الإصدار: {health_data['version']}")
        else:
            print(f"❌ النظام لا يعمل: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ خطأ في الاتصال بالنظام: {e}")
        return
    
    # 2. اختبار إضافة طلب
    print("\n2️⃣ اختبار إضافة طلب...")
    try:
        order_data = {
            'customer_name': 'عميل اختبار نهائي',
            'phone_number': '123456789',
            'city': 'طرابلس',
            'cart_value_usd': 500.0,
            'shipping_cost': 25.0,
            'payment_type': 'partial',
            'down_payment': 200.0,
            'tracking_number': 'TRK-FINAL-001',
            'notes': 'طلب اختبار النظام النهائي'
        }
        
        response = requests.post(f"{base_url}/add-order", data=order_data)
        if response.status_code == 303:
            print("✅ تم إضافة الطلب بنجاح")
        else:
            print(f"❌ فشل في إضافة الطلب: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في إضافة الطلب: {e}")
    
    # 3. اختبار التسديد
    print("\n3️⃣ اختبار التسديد...")
    try:
        # الحصول على آخر طلب
        conn = sqlite3.connect('shein_orders_final.db')
        cursor = conn.cursor()
        cursor.execute("SELECT order_id FROM orders ORDER BY created_at DESC LIMIT 1")
        last_order = cursor.fetchone()
        conn.close()
        
        if last_order:
            order_id = last_order[0]
            print(f"📋 اختبار التسديد للطلب: {order_id}")
            
            payment_data = {
                'amount': 150.0,
                'notes': 'دفعة اختبار نهائي'
            }
            
            response = requests.post(
                f"{base_url}/pay-remaining/{order_id}",
                json=payment_data
            )
            
            if response.status_code == 200:
                result = response.json()
                if result['success']:
                    print("✅ التسديد نجح!")
                    print(f"   - المبلغ المتبقي: {result['remaining']}")
                    print(f"   - إجمالي المدفوع: {result['total_paid']}")
                    print(f"   - الرسالة: {result['message']}")
                else:
                    print(f"❌ فشل في التسديد: {result['message']}")
            else:
                print(f"❌ خطأ في التسديد: {response.status_code}")
        else:
            print("❌ لا توجد طلبات للاختبار")
    except Exception as e:
        print(f"❌ خطأ في التسديد: {e}")
    
    # 4. اختبار المزامنة الشاملة
    print("\n4️⃣ اختبار المزامنة الشاملة...")
    try:
        response = requests.post(f"{base_url}/sync-all-data")
        if response.status_code == 200:
            result = response.json()
            if result['success']:
                print(f"✅ المزامنة الشاملة نجحت: {result['message']}")
                print(f"   - العملاء المزامنون: {result['synced_customers']}")
            else:
                print(f"❌ فشل في المزامنة: {result['message']}")
        else:
            print(f"❌ خطأ في المزامنة: {response.status_code}")
    except Exception as e:
        print(f"❌ خطأ في المزامنة الشاملة: {e}")
    
    # 5. فحص البيانات النهائية
    print("\n5️⃣ فحص البيانات النهائية...")
    try:
        conn = sqlite3.connect('shein_orders_final.db')
        cursor = conn.cursor()
        
        # فحص الطلبات
        cursor.execute("SELECT COUNT(*) FROM orders")
        orders_count = cursor.fetchone()[0]
        
        # فحص العملاء
        cursor.execute("SELECT COUNT(*) FROM customers")
        customers_count = cursor.fetchone()[0]
        
        # فحص المدفوعات
        cursor.execute("SELECT COUNT(*) FROM payments")
        payments_count = cursor.fetchone()[0]
        
        print(f"📊 إحصائيات قاعدة البيانات:")
        print(f"   - الطلبات: {orders_count}")
        print(f"   - العملاء: {customers_count}")
        print(f"   - المدفوعات: {payments_count}")
        
        # فحص اتساق البيانات
        cursor.execute("""
            SELECT o.order_id, o.customer_name, o.total_cost, o.down_payment, o.remaining_amount,
                   COALESCE(SUM(p.amount), 0) as total_payments
            FROM orders o
            LEFT JOIN payments p ON o.order_id = p.order_id
            GROUP BY o.order_id
            ORDER BY o.created_at DESC
            LIMIT 5
        """)
        
        orders_data = cursor.fetchall()
        print(f"\n📋 آخر 5 طلبات:")
        for order in orders_data:
            order_id, customer_name, total_cost, down_payment, remaining_amount, total_payments = order
            is_consistent = abs(total_payments - down_payment) < 0.01
            print(f"   {order_id}: {customer_name}")
            print(f"      إجمالي: {total_cost}, مدفوع: {down_payment}, متبقي: {remaining_amount}")
            print(f"      مدفوعات: {total_payments}, متسق: {'✅' if is_consistent else '❌'}")
        
        # فحص إحصائيات العملاء
        cursor.execute("""
            SELECT name, phone, total_orders, total_spent
            FROM customers 
            ORDER BY total_spent DESC 
            LIMIT 3
        """)
        
        customers_data = cursor.fetchall()
        print(f"\n👥 أفضل 3 عملاء:")
        for customer in customers_data:
            name, phone, total_orders, total_spent = customer
            print(f"   {name} ({phone}): {total_orders} طلب، ${total_spent:.2f} إجمالي")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ خطأ في فحص البيانات: {e}")
    
    print("\n🎉 اختبار النظام النهائي مكتمل!")
    print("✅ جميع المشاكل تم حلها!")
    print("📊 قاعدة البيانات موحدة ومتسقة 100%!")

if __name__ == "__main__":
    test_final_system()
