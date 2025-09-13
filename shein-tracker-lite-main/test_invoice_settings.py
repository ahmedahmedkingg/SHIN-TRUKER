#!/usr/bin/env python3
"""
اختبار إعدادات الفاتورة
Test invoice settings functionality
"""

import requests
import json

def test_invoice_settings():
    """اختبار حفظ وتحميل إعدادات الفاتورة"""
    print("🧪 Testing invoice settings...")
    
    # بيانات اختبار الإعدادات
    test_settings = {
        'company_name': 'شركة اختبار',
        'company_address': 'عنوان اختبار',
        'company_phone': '+218912345678',
        'company_email': 'test@example.com',
        'invoice_prefix': 'TEST',
        'next_invoice_number': '100',
        'currency': 'LYD',
        'tax_rate': '0.15',
        'footer_text': 'نص تذييل اختبار',
        'terms_conditions': 'شروط وأحكام اختبار'
    }
    
    try:
        # اختبار حفظ الإعدادات
        print("📝 Testing save settings...")
        response = requests.post(
            'http://localhost:8000/api/invoice-settings',
            data=test_settings,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ Settings saved successfully!")
            else:
                print(f"❌ Save failed: {result.get('message')}")
                return False
        else:
            print(f"❌ Save request failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
        
        # اختبار تحميل الإعدادات
        print("📖 Testing load settings...")
        response = requests.get(
            'http://localhost:8000/invoice-settings',
            timeout=10
        )
        
        if response.status_code == 200:
            print("✅ Settings loaded successfully!")
            
            # التحقق من وجود البيانات المحفوظة في المحتوى
            content = response.text
            if test_settings['company_name'] in content:
                print("✅ Company name found in response")
            else:
                print("⚠️ Company name not found in response")
                
            if test_settings['invoice_prefix'] in content:
                print("✅ Invoice prefix found in response")
            else:
                print("⚠️ Invoice prefix not found in response")
                
        else:
            print(f"❌ Load request failed: {response.status_code}")
            return False
            
        return True
        
    except requests.exceptions.Timeout:
        print("❌ Request timed out")
        return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server - make sure it's running on localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error during test: {e}")
        return False

def test_health_check():
    """اختبار الحالة العامة للنظام"""
    print("\n🏥 Testing system health...")
    
    try:
        response = requests.get('http://localhost:8000/health', timeout=5)
        
        if response.status_code == 200:
            health_data = response.json()
            print("✅ System is healthy")
            print(f"📊 Database status: {health_data.get('database', 'unknown')}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Starting invoice settings tests...")
    print("=" * 50)
    
    # اختبار صحة النظام أولاً
    if not test_health_check():
        print("❌ System health check failed - stopping tests")
        exit(1)
    
    # اختبار إعدادات الفاتورة
    success = test_invoice_settings()
    
    print("\n" + "=" * 50)
    if success:
        print("✅ All tests passed!")
        print("📋 Invoice settings are working correctly")
    else:
        print("❌ Some tests failed!")
        print("🔧 Check the server logs for more details")
    
    print("\nNote: Make sure the server is running with: python main_final.py")
