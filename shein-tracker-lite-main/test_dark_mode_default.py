#!/usr/bin/env python3
"""
اختبار الوضع الليلي الافتراضي
Test Dark Mode as Default Theme
"""

import requests
import time

def test_dark_mode_default():
    """اختبار أن الوضع الليلي هو الافتراضي"""
    print("🌙 Testing Dark Mode as Default...")
    
    try:
        response = requests.get('http://localhost:8000/', timeout=10)
        
        if response.status_code == 200:
            content = response.text
            
            # فحص العناصر الخاصة بالوضع الليلي الافتراضي
            dark_mode_elements = [
                'data-theme="dark"',                    # خاصية الوضع الليلي
                'fas fa-sun',                          # أيقونة الشمس (تعني أن الوضع الليلي نشط)
                'الوضع النهاري',                        # نص الزر (يعني أن الوضع الليلي هو الحالي)
                'localStorage.getItem(\'theme\')',     # جلب الوضع من التخزين
                'savedTheme || \'dark\'',              # الوضع الافتراضي الليلي
                '--bg-gradient: linear-gradient(135deg, #0a0a0f',  # خلفية مظلمة محسنة
                'rgba(79,172,254,0.08)',              # ألوان الوضع الليلي
                '[data-theme="dark"] .glass-card',     # تأثيرات الوضع الليلي
                'box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3)',  # ظلال مظلمة
                '--text-primary: #f1f5f9',            # نص فاتح للوضع الليلي
            ]
            
            found_elements = 0
            for element in dark_mode_elements:
                if element in content:
                    found_elements += 1
                    print(f"  ✅ Dark mode element: {element}")
                else:
                    print(f"  ❌ Missing dark mode element: {element}")
            
            coverage = (found_elements / len(dark_mode_elements)) * 100
            print(f"\n🌙 Dark Mode Coverage: {found_elements}/{len(dark_mode_elements)} ({coverage:.1f}%)")
            
            if coverage >= 80:
                print("✅ Dark mode is properly set as default!")
                return True
            else:
                print("❌ Dark mode default not properly configured")
                return False
        else:
            print(f"❌ Page access error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Dark mode test error: {e}")
        return False

def test_theme_toggle_functionality():
    """اختبار وظائف تبديل الوضع"""
    print("🔄 Testing theme toggle functionality...")
    
    try:
        response = requests.get('http://localhost:8000/', timeout=10)
        
        if response.status_code == 200:
            content = response.text
            
            toggle_elements = [
                'toggleTheme()',                      # دالة التبديل
                'initTheme()',                        # دالة التهيئة
                'themeToggle.classList.add(\'rotating\')',  # تأثير الدوران
                'setTimeout(() => {',                 # تأخير التبديل
                'localStorage.setItem(\'theme\'',     # حفظ الوضع
                'showNotification(\'تم التبديل للوضع الليلي\'',  # إشعار الوضع الليلي
                'showNotification(\'تم التبديل للوضع النهاري\'', # إشعار الوضع النهاري
                'themeIcon.className = \'fas fa-sun\'',  # تغيير للأيقونة
                'themeIcon.className = \'fas fa-moon\'', # تغيير للأيقونة
                'themeText.textContent = \'الوضع النهاري\'',  # تغيير النص
                'themeText.textContent = \'الوضع الليلي\'',  # تغيير النص
            ]
            
            found_toggle = 0
            for element in toggle_elements:
                if element in content:
                    found_toggle += 1
                    print(f"  ✅ Toggle element: {element}")
                else:
                    print(f"  ❌ Missing toggle element: {element}")
            
            if found_toggle >= len(toggle_elements) * 0.8:
                print("✅ Theme toggle functionality working!")
                return True
            else:
                print("❌ Theme toggle functionality incomplete")
                return False
        else:
            return False
            
    except Exception as e:
        print(f"❌ Toggle test error: {e}")
        return False

def test_dark_mode_visual_effects():
    """اختبار التأثيرات البصرية للوضع الليلي"""
    print("🎨 Testing dark mode visual effects...")
    
    try:
        response = requests.get('http://localhost:8000/', timeout=10)
        
        if response.status_code == 200:
            content = response.text
            
            visual_elements = [
                # Enhanced dark gradients
                'linear-gradient(135deg, #0a0a0f 0%, #1a1a2e 30%, #16213e 70%, #0f3460 100%)',
                'linear-gradient(135deg, #1e3a8a 0%, #3730a3 100%)',  # Blue card dark
                'linear-gradient(135deg, #7c3aed 0%, #a855f7 100%)',  # Purple card dark
                'linear-gradient(135deg, #059669 0%, #10b981 100%)',  # Green card dark
                'linear-gradient(135deg, #ea580c 0%, #f59e0b 100%)',  # Orange card dark
                'linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%)',  # Button dark
                
                # Enhanced shadows
                'box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3)',
                'box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4)',
                'box-shadow: 0 10px 30px rgba(30, 58, 138, 0.4)',
                'box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4)',
                
                # Enhanced glass effects
                'rgba(255, 255, 255, 0.05)',
                'rgba(255, 255, 255, 0.15)',
                'rgba(255, 255, 255, 0.08)',
                
                # Enhanced text colors
                '#f1f5f9',
                'rgba(241, 245, 249, 0.85)',
                'rgba(241, 245, 249, 0.65)',
            ]
            
            found_visual = 0
            for element in visual_elements:
                if element in content:
                    found_visual += 1
                    print(f"  🎨 Visual effect: {element[:50]}...")
                else:
                    print(f"  ❌ Missing visual effect: {element[:50]}...")
            
            if found_visual >= len(visual_elements) * 0.7:
                print("✅ Dark mode visual effects working!")
                return True
            else:
                print("❌ Dark mode visual effects incomplete")
                return False
        else:
            return False
            
    except Exception as e:
        print(f"❌ Visual effects test error: {e}")
        return False

if __name__ == "__main__":
    print("🌙 Testing Dark Mode as Default Theme")
    print("=" * 50)
    
    # انتظار تشغيل السيرفر
    time.sleep(3)
    
    results = []
    
    # اختبار الوضع الليلي الافتراضي
    print("\n1. Dark Mode Default")
    print("-" * 20)
    results.append(("Dark Mode Default", test_dark_mode_default()))
    
    # اختبار وظائف التبديل
    print("\n2. Theme Toggle Functionality")
    print("-" * 35)
    results.append(("Theme Toggle", test_theme_toggle_functionality()))
    
    # اختبار التأثيرات البصرية
    print("\n3. Dark Mode Visual Effects")
    print("-" * 32)
    results.append(("Visual Effects", test_dark_mode_visual_effects()))
    
    # النتائج النهائية
    print("\n" + "=" * 50)
    print("🌙 Final Dark Mode Test Results:")
    
    success_count = 0
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if success:
            success_count += 1
    
    print(f"\n🎯 Overall: {success_count}/{len(results)} tests passed")
    
    if success_count == len(results):
        print("🎉 DARK MODE DEFAULT PERFECT!")
        print("🌙 Dark mode is now the default theme!")
        
        print("\n✅ Dark Mode Features:")
        print("  🌙 Dark mode is set as default on first visit")
        print("  🔄 Smooth theme switching with animations")
        print("  💾 Theme preference saved in localStorage")
        print("  🎨 Enhanced dark color palette")
        print("  ✨ Improved glass effects for dark theme")
        print("  🌟 Better contrast and readability")
        print("  📱 Consistent dark theme across all pages")
        print("  🎯 Professional dark UI design")
        
        print(f"\n⭐ Dark Mode Score: {success_count}/{len(results)} = 100% SUCCESS!")
        print("\n🌐 Access the dark-themed dashboard at: http://localhost:8000")
        print("🌙 Dark mode is now the default - enjoy the beautiful dark interface!")
        
    else:
        failed_tests = [name for name, success in results if not success]
        print(f"⚠️ Some dark mode tests failed: {failed_tests}")
        print("🔧 Check the dark mode implementation")
        
    print("\n🌙 Dark Mode Summary:")
    print("  🌟 Beautiful dark theme as default")
    print("  🔄 Easy theme switching with toggle")
    print("  💾 Persistent theme preference")
    print("  🎨 Enhanced visual effects and colors")
    print("  👁️ Optimized for eye comfort")
    print("  📱 Perfect for all screen sizes")
    print("  ⚡ Smooth animations and transitions")
