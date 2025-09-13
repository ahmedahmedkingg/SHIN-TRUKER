#!/usr/bin/env python3
"""
اختبار التحسينات والأداء
Test optimizations and performance improvements
"""

import requests
import time
import json

def test_add_order_performance():
    """اختبار أداء إضافة الطلبات"""
    print("🧪 Testing order addition performance...")
    
    # بيانات اختبار
    test_data = {
        'customer_name': 'Test Customer',
        'phone_number': '0912345678',
        'city': 'طرابلس',
        'cart_value_usd': 50.0,
        'shipping_cost': 5.0,
        'payment_type': 'partial',
        'down_payment': 20.0,
        'tracking_number': 'TEST123',
        'notes': 'Test order for performance testing'
    }
    
    start_time = time.time()
    
    try:
        # إرسال طلب إضافة
        response = requests.post(
            'http://localhost:8000/add-order',
            data=test_data,
            allow_redirects=False,
            timeout=10
        )
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        print(f"⏱️ Order addition time: {execution_time:.3f} seconds")
        
        if response.status_code == 303:
            print("✅ Order added successfully!")
            
            if execution_time < 1.0:
                print("🚀 Performance: EXCELLENT (< 1 second)")
            elif execution_time < 2.0:
                print("👍 Performance: GOOD (< 2 seconds)")
            else:
                print("⚠️ Performance: NEEDS IMPROVEMENT (> 2 seconds)")
                
        else:
            print(f"❌ Order addition failed with status: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.Timeout:
        print("❌ Request timed out - performance issue detected")
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server - make sure it's running on localhost:8000")
    except Exception as e:
        print(f"❌ Error during test: {e}")

def test_health_endpoint():
    """اختبار صحة النظام"""
    print("\n🏥 Testing system health...")
    
    try:
        response = requests.get('http://localhost:8000/health', timeout=5)
        
        if response.status_code == 200:
            health_data = response.json()
            print("✅ System is healthy")
            print(f"📊 Database status: {health_data.get('database', 'unknown')}")
            print(f"📈 Orders count: {health_data.get('orders_count', 'unknown')}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Health check error: {e}")

if __name__ == "__main__":
    print("🚀 Starting optimization tests...")
    print("=" * 50)
    
    # اختبار صحة النظام أولاً
    test_health_endpoint()
    
    # اختبار أداء إضافة الطلبات
    test_add_order_performance()
    
    print("\n" + "=" * 50)
    print("✅ Tests completed!")
    print("\nNote: Make sure the server is running with: python main_final.py")
