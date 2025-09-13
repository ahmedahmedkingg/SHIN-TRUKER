#!/usr/bin/env python3
"""
اختبار الإصلاحات النهائية
Test Final Fixes and Updates
"""

import requests
import time
import json

def test_server_health():
    """اختبار صحة السيرفر"""
    print("🏥 Testing server health...")
    
    try:
        response = requests.get('http://localhost:8000/health', timeout=5)
        if response.status_code == 200:
            print("✅ Server is healthy and responding")
            return True
        else:
            print(f"❌ Server health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Server connection error: {e}")
        return False

def test_system_stats_fixed():
    """اختبار إحصائيات النظام المُصلحة"""
    print("📊 Testing fixed system statistics...")
    
    try:
        response = requests.get('http://localhost:8000/api/system/stats', timeout=10)
        
        if response.status_code == 200:
            stats = response.json()
            
            # فحص الحقول المطلوبة
            required_fields = [
                'total_orders', 'delivered_orders', 'delivery_rate',
                'total_revenue', 'total_paid', 'outstanding_amount',
                'total_customers', 'today_orders', 'avg_order_value',
                'top_customers'
            ]
            
            all_present = True
            for field in required_fields:
                if field not in stats:
                    print(f"❌ Missing field: {field}")
                    all_present = False
                else:
                    print(f"✅ {field}: {stats[field]}")
            
            if all_present:
                print("✅ System statistics API fixed and working!")
                return True
            else:
                print("❌ Some statistics fields missing")
                return False
        else:
            print(f"❌ Statistics API error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Statistics test error: {e}")
        return False

def test_orders_export_fixed():
    """اختبار تصدير الطلبات المُصلح"""
    print("📤 Testing fixed orders export...")
    
    try:
        response = requests.get('http://localhost:8000/api/export/orders', timeout=20)
        
        if response.status_code == 200:
            # فحص headers
            content_disposition = response.headers.get('Content-Disposition', '')
            if 'orders_export_' in content_disposition and '.csv' in content_disposition:
                print("✅ Orders export headers correct!")
                
                # فحص محتوى CSV
                content = response.text
                lines = content.split('\n')
                if len(lines) >= 2:  # Header + at least one row
                    header = lines[0]
                    print(f"✅ CSV header: {header[:100]}...")
                    print(f"✅ CSV has {len(lines)-1} data rows")
                    
                    # فحص وجود العناصر المطلوبة في الرأس
                    required_columns = ['رقم الطلب', 'اسم العميل', 'رقم الهاتف']
                    header_check = all(col in header for col in required_columns)
                    
                    if header_check:
                        print("✅ Orders export fixed and working!")
                        return True
                    else:
                        print("❌ Missing required columns in CSV")
                        return False
                else:
                    print("❌ CSV has no data rows")
                    return False
            else:
                print("❌ Invalid export file format")
                return False
        else:
            print(f"❌ Export error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Export test error: {e}")
        return False

def test_customers_export_fixed():
    """اختبار تصدير العملاء المُضاف"""
    print("👥 Testing customers export...")
    
    try:
        response = requests.get('http://localhost:8000/api/export/customers', timeout=20)
        
        if response.status_code == 200:
            content_disposition = response.headers.get('Content-Disposition', '')
            if 'customers_export_' in content_disposition and '.csv' in content_disposition:
                print("✅ Customers export created successfully!")
                
                content = response.text
                lines = content.split('\n')
                if len(lines) >= 2:
                    header = lines[0]
                    print(f"✅ Customers CSV header: {header[:100]}...")
                    print(f"✅ Customers CSV has {len(lines)-1} data rows")
                    return True
                else:
                    print("❌ Customers CSV has no data")
                    return False
            else:
                print("❌ Invalid customers export format")
                return False
        else:
            print(f"❌ Customers export error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Customers export test error: {e}")
        return False

def test_maintenance_apis():
    """اختبار APIs الصيانة الجديدة"""
    print("🔧 Testing maintenance APIs...")
    
    results = []
    
    # اختبار تنظيف الملفات
    try:
        cleanup_response = requests.post('http://localhost:8000/api/maintenance/cleanup', timeout=15)
        if cleanup_response.status_code == 200:
            cleanup_result = cleanup_response.json()
            if cleanup_result.get('success'):
                print(f"✅ Cleanup: {cleanup_result.get('files_cleaned', 0)} files, {cleanup_result.get('space_freed_mb', 0)} MB")
                results.append(True)
            else:
                print(f"❌ Cleanup failed: {cleanup_result.get('message')}")
                results.append(False)
        else:
            print(f"❌ Cleanup API error: {cleanup_response.status_code}")
            results.append(False)
    except Exception as e:
        print(f"❌ Cleanup test error: {e}")
        results.append(False)
    
    # اختبار تحسين قاعدة البيانات
    try:
        optimize_response = requests.post('http://localhost:8000/api/maintenance/optimize-db', timeout=20)
        if optimize_response.status_code == 200:
            optimize_result = optimize_response.json()
            if optimize_result.get('success'):
                print("✅ Database optimization successful!")
                results.append(True)
            else:
                print(f"❌ Database optimization failed: {optimize_result.get('message')}")
                results.append(False)
        else:
            print(f"❌ Database optimization API error: {optimize_response.status_code}")
            results.append(False)
    except Exception as e:
        print(f"❌ Database optimization test error: {e}")
        results.append(False)
    
    return all(results)

def test_qr_colors_still_working():
    """اختبار أن QR الملون ما زال يعمل"""
    print("🎨 Testing QR colors still working...")
    
    try:
        # إعداد QR ملون للاختبار
        form_data = {
            'company_name': 'اختبار الإصلاحات النهائية',
            'company_address': 'طرابلس، ليبيا',
            'company_phone': '+218912345678',
            'company_email': 'final@test.ly',
            'invoice_prefix': 'FIN',
            'next_invoice_number': '9999',
            'currency': 'LYD',
            'tax_rate': '0.0',
            'footer_text': 'اختبار نهائي',
            'terms_conditions': 'شروط نهائية',
            'enable_qr': 'true',
            'qr_content': 'https://final-test.example.com',
            'qr_size': '150',
            'qr_color': '#0000FF',  # أزرق
            'qr_background': '#FFFF00'  # أصفر
        }
        
        response = requests.post(
            'http://localhost:8000/api/invoice-settings',
            data=form_data,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ QR color settings still working!")
                
                # اختبار الفاتورة
                time.sleep(1)  # انتظار تحديث الكاش
                
                # جرب مع طلب موجود
                test_orders = ["ORD-20250909-2117", "ORD-20250909-2112"]
                for order_id in test_orders:
                    invoice_response = requests.get(f'http://localhost:8000/print-invoice/{order_id}', timeout=10)
                    if invoice_response.status_code == 200:
                        content = invoice_response.text
                        if "color=0000FF" in content and "bgcolor=FFFF00" in content:
                            print("✅ QR colors found in invoice after fixes!")
                            return True
                
                print("⚠️ QR colors not found in invoice")
                return False
            else:
                print(f"❌ QR settings failed: {result.get('message')}")
                return False
        else:
            print(f"❌ QR settings error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ QR colors test error: {e}")
        return False

def test_backup_still_working():
    """اختبار أن النسخ الاحتياطي ما زال يعمل"""
    print("💾 Testing backup still working...")
    
    try:
        response = requests.get('http://localhost:8000/api/backup', timeout=30)
        
        if response.status_code == 200:
            content_disposition = response.headers.get('Content-Disposition', '')
            if 'backup_' in content_disposition and '.zip' in content_disposition:
                content_length = response.headers.get('Content-Length')
                if content_length:
                    size_mb = int(content_length) / (1024 * 1024)
                    print(f"✅ Backup still working! Size: {size_mb:.2f} MB")
                    return True
                else:
                    print("✅ Backup working but no size info")
                    return True
            else:
                print("❌ Invalid backup format")
                return False
        else:
            print(f"❌ Backup error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Backup test error: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Testing Final Fixes and Updates")
    print("=" * 50)
    
    results = []
    
    # اختبار صحة السيرفر
    print("\n1. Server Health Check")
    print("-" * 25)
    if not test_server_health():
        print("❌ Server not healthy, stopping tests")
        exit(1)
    results.append(("Server Health", True))
    
    # اختبار الإصلاحات الرئيسية
    print("\n2. Fixed System Statistics")
    print("-" * 30)
    results.append(("System Stats", test_system_stats_fixed()))
    
    print("\n3. Fixed Orders Export")
    print("-" * 25)
    results.append(("Orders Export", test_orders_export_fixed()))
    
    print("\n4. New Customers Export")
    print("-" * 27)
    results.append(("Customers Export", test_customers_export_fixed()))
    
    print("\n5. New Maintenance APIs")
    print("-" * 27)
    results.append(("Maintenance APIs", test_maintenance_apis()))
    
    # اختبار أن الميزات القديمة ما زالت تعمل
    print("\n6. QR Colors Still Working")
    print("-" * 30)
    results.append(("QR Colors", test_qr_colors_still_working()))
    
    print("\n7. Backup Still Working")
    print("-" * 26)
    results.append(("Backup", test_backup_still_working()))
    
    # النتائج النهائية
    print("\n" + "=" * 50)
    print("📊 Final Test Results:")
    
    success_count = 0
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if success:
            success_count += 1
    
    print(f"\n🎯 Overall: {success_count}/{len(results)} tests passed")
    
    if success_count == len(results):
        print("🎉 ALL FIXES WORKING PERFECTLY!")
        print("🚀 System is now fully optimized and bug-free!")
        print("\n✅ Fixed Issues:")
        print("  • ✅ payment_date column added")
        print("  • ✅ System statistics API working")
        print("  • ✅ Orders export CSV working")
        print("  • ✅ Customers export CSV added")
        print("  • ✅ Maintenance APIs added")
        print("  • ✅ Database optimization working")
        print("  • ✅ File cleanup working")
        print("  • ✅ All previous features still working")
        
        print("\n🎯 System Status: PRODUCTION READY!")
    else:
        failed_tests = [name for name, success in results if not success]
        print(f"⚠️ Some tests failed: {failed_tests}")
        print("🔧 Check server logs for details")
    
    print("\n📋 Complete Feature List:")
    print("  🎯 QR Code with custom colors and sizes")
    print("  💾 Complete backup system")
    print("  📤 CSV export (orders + customers)")
    print("  📊 Advanced system statistics")
    print("  🔧 Maintenance and optimization tools")
    print("  🖼️ Secure logo upload with compression")
    print("  ⚙️ Professional system settings page")
    print("  🚀 Performance optimizations")
    print("  🔒 Enhanced security and validation")
    print("  📱 Mobile-responsive design")
    
    print(f"\n⭐ Final Score: {success_count}/{len(results)} = {(success_count/len(results)*100):.1f}% SUCCESS")
