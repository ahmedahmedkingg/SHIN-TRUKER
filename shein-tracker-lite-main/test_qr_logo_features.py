#!/usr/bin/env python3
"""
اختبار ميزات QR Code ورفع اللوقو
Test QR Code and Logo upload features
"""

import requests
import webbrowser
import time
import os

def test_logo_upload():
    """اختبار رفع اللوقو"""
    print("📁 Testing logo upload...")
    
    # إنشاء ملف تجريبي بسيط (نص يحاكي صورة)
    test_logo_content = b"Test Logo Content - This would be image data"
    test_logo_path = "test_logo.png"
    
    try:
        # إنشاء ملف تجريبي
        with open(test_logo_path, "wb") as f:
            f.write(test_logo_content)
        
        # بيانات النموذج
        form_data = {
            'company_name': 'شركة تجربة اللوقو',
            'company_address': 'طرابلس، ليبيا',
            'company_phone': '+218912345678',
            'company_email': 'test@logo.ly',
            'invoice_prefix': 'LOG',
            'next_invoice_number': '1001',
            'currency': 'LYD',
            'tax_rate': '0.1',
            'footer_text': 'تجربة رفع اللوقو',
            'terms_conditions': 'شروط تجريبية',
            'enable_qr': 'false',
            'qr_content': '',
            'qr_size': '150'
        }
        
        # رفع الملف
        with open(test_logo_path, "rb") as logo_file:
            files = {'logo': ('test_logo.png', logo_file, 'image/png')}
            
            response = requests.post(
                'http://localhost:8000/api/invoice-settings',
                data=form_data,
                files=files,
                timeout=10
            )
        
        # حذف الملف التجريبي
        os.remove(test_logo_path)
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ Logo upload successful!")
                if result.get('logo_url'):
                    print(f"📄 Logo saved to: {result['logo_url']}")
                return True
            else:
                print(f"❌ Logo upload failed: {result.get('message')}")
                return False
        else:
            print(f"❌ HTTP error: {response.status_code}")
            return False
            
    except Exception as e:
        # تنظيف في حالة الخطأ
        if os.path.exists(test_logo_path):
            os.remove(test_logo_path)
        print(f"❌ Logo upload error: {e}")
        return False

def test_qr_settings():
    """اختبار إعدادات QR Code"""
    print("🔳 Testing QR Code settings...")
    
    form_data = {
        'company_name': 'شركة تجربة QR',
        'company_address': 'طرابلس، ليبيا',
        'company_phone': '+218912345678',
        'company_email': 'test@qr.ly',
        'invoice_prefix': 'QR',
        'next_invoice_number': '2001',
        'currency': 'LYD',
        'tax_rate': '0.15',
        'footer_text': 'تجربة QR Code',
        'terms_conditions': 'شروط مع QR',
        'enable_qr': 'true',
        'qr_content': 'https://example.com/company',
        'qr_size': '150'
    }
    
    try:
        response = requests.post(
            'http://localhost:8000/api/invoice-settings',
            data=form_data,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ QR Code settings saved successfully!")
                return True
            else:
                print(f"❌ QR settings failed: {result.get('message')}")
                return False
        else:
            print(f"❌ HTTP error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ QR settings error: {e}")
        return False

def test_invoice_with_qr():
    """اختبار الفاتورة مع QR Code"""
    print("📄 Testing invoice with QR Code...")
    
    try:
        # الحصول على طلب للاختبار
        health_response = requests.get('http://localhost:8000/', timeout=5)
        if health_response.status_code != 200:
            print("❌ Cannot access dashboard")
            return False
        
        # البحث عن طلب في المحتوى
        content = health_response.text
        test_order_ids = ["ORD-20250909-2117", "ORD-20250909-2112"]
        
        for order_id in test_order_ids:
            if order_id in content:
                print(f"✅ Found test order: {order_id}")
                
                # فتح الفاتورة
                invoice_url = f"http://localhost:8000/print-invoice/{order_id}"
                invoice_response = requests.get(invoice_url, timeout=10)
                
                if invoice_response.status_code == 200:
                    invoice_content = invoice_response.text
                    
                    # فحص وجود QR Code في المحتوى
                    if "qrserver.com" in invoice_content and "qr-code" in invoice_content:
                        print("✅ QR Code found in invoice!")
                        print("📱 QR Code API URL included")
                        
                        # فتح في المتصفح للمراجعة البصرية
                        try:
                            webbrowser.open(invoice_url)
                            print("🌐 Invoice with QR opened in browser")
                        except:
                            print(f"🔗 Manual link: {invoice_url}")
                        
                        return True
                    else:
                        print("⚠️ QR Code not found in invoice content")
                        return False
                else:
                    print(f"❌ Invoice load failed: {invoice_response.status_code}")
                    return False
        
        print("⚠️ No test orders found")
        return False
        
    except Exception as e:
        print(f"❌ Invoice test error: {e}")
        return False

def test_settings_page():
    """اختبار صفحة الإعدادات"""
    print("⚙️ Testing settings page...")
    
    try:
        response = requests.get('http://localhost:8000/invoice-settings', timeout=10)
        
        if response.status_code == 200:
            content = response.text
            
            # فحص وجود العناصر الجديدة
            checks = [
                ("QR Code settings", "إعدادات QR Code" in content),
                ("QR enable checkbox", "enableQR" in content),
                ("QR content input", "qrContent" in content),
                ("QR size select", "qrSize" in content),
                ("Logo upload", "logoUpload" in content),
                ("QR preview", "qrPreview" in content)
            ]
            
            all_good = True
            for check_name, check_result in checks:
                if check_result:
                    print(f"✅ {check_name} found")
                else:
                    print(f"❌ {check_name} missing")
                    all_good = False
            
            if all_good:
                print("✅ All new features found in settings page!")
                # فتح الصفحة للمراجعة
                try:
                    webbrowser.open('http://localhost:8000/invoice-settings')
                    print("🌐 Settings page opened in browser")
                except:
                    print("🔗 Manual link: http://localhost:8000/invoice-settings")
                
            return all_good
        else:
            print(f"❌ Settings page error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Settings page test error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Testing QR Code and Logo Features")
    print("=" * 50)
    
    # التحقق من توفر السيرفر
    try:
        health = requests.get('http://localhost:8000/health', timeout=5)
        if health.status_code != 200:
            print("❌ Server not responding")
            exit(1)
        print("✅ Server is running")
    except:
        print("❌ Cannot connect to server")
        exit(1)
    
    results = []
    
    # اختبار صفحة الإعدادات
    print("\n1. Testing Settings Page UI")
    print("-" * 30)
    results.append(("Settings Page", test_settings_page()))
    
    # اختبار رفع اللوقو
    print("\n2. Testing Logo Upload")
    print("-" * 30)
    results.append(("Logo Upload", test_logo_upload()))
    
    # اختبار QR Code
    print("\n3. Testing QR Code Settings")
    print("-" * 30)
    results.append(("QR Settings", test_qr_settings()))
    
    # اختبار الفاتورة مع QR
    print("\n4. Testing Invoice with QR")
    print("-" * 30)
    results.append(("Invoice QR", test_invoice_with_qr()))
    
    # النتائج النهائية
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    success_count = 0
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if success:
            success_count += 1
    
    print(f"\n🎯 Overall: {success_count}/{len(results)} tests passed")
    
    if success_count == len(results):
        print("🎉 All features working perfectly!")
        print("📱 QR Code and Logo upload are ready to use!")
    else:
        print("⚠️ Some features need attention")
        print("🔧 Check server logs for more details")
    
    print("\n📋 Features tested:")
    print("  • QR Code in invoice footer (right side)")
    print("  • Logo upload and storage")
    print("  • QR Code settings (enable/disable)")
    print("  • QR Code content and size options")
    print("  • Settings page UI components")
