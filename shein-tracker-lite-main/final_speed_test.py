import requests
import time

print('🎯 اختبار سرعة التسديد النهائي...')
print('=' * 60)

def test_system():
    """اختبار النظام"""
    try:
        # اختبار الاتصال
        health = requests.get('http://localhost:8000/health', timeout=5)
        print(f'✅ النظام متصل: {health.status_code}')
        return True
    except:
        print('❌ النظام غير متصل')
        return False

def test_normal_payment():
    """اختبار التسديد العادي"""
    print('\n💰 اختبار التسديد العادي...')
    
    try:
        start_time = time.time()
        
        response = requests.post(
            'http://localhost:8000/pay-remaining/ORD-20250909-0608',
            json={'amount': 0.05, 'notes': 'اختبار عادي'},
            timeout=15
        )
        
        duration = time.time() - start_time
        
        print(f'⏱️  الوقت: {duration:.3f}s')
        print(f'📊 الحالة: {response.status_code}')
        
        if response.status_code == 200:
            result = response.json()
            print(f'✅ نجح التسديد')
            print(f'💰 المتبقي: ${result.get("remaining", 0):.2f}')
            return duration
        else:
            print(f'❌ فشل: {response.text}')
            return None
            
    except Exception as e:
        print(f'❌ خطأ: {e}')
        return None

def test_ultra_payment():
    """اختبار التسديد الفائق"""
    print('\n⚡ اختبار التسديد الفائق...')
    
    try:
        start_time = time.time()
        
        response = requests.post(
            'http://localhost:8000/ultra-fast-pay/ORD-20250909-0608',
            json={'amount': 0.05, 'notes': 'اختبار فائق'},
            timeout=15
        )
        
        duration = time.time() - start_time
        
        print(f'⏱️  الوقت: {duration:.3f}s')
        print(f'📊 الحالة: {response.status_code}')
        
        if response.status_code == 200:
            result = response.json()
            print(f'✅ نجح التسديد الفائق')
            print(f'💰 المتبقي: ${result.get("remaining", 0):.2f}')
            print(f'⚡ وقت الخادم: {result.get("execution_time", "غير محدد")}')
            return duration
        elif response.status_code == 404:
            print('❌ الـ endpoint الفائق غير موجود')
            return None
        else:
            print(f'❌ فشل: {response.text}')
            return None
            
    except Exception as e:
        print(f'❌ خطأ: {e}')
        return None

if __name__ == '__main__':
    # انتظار النظام
    time.sleep(3)
    
    if test_system():
        # اختبار التسديد العادي
        normal_time = test_normal_payment()
        
        # اختبار التسديد الفائق
        ultra_time = test_ultra_payment()
        
        # المقارنة
        print('\n📊 مقارنة الأداء:')
        print('=' * 40)
        
        if normal_time:
            print(f'🐌 التسديد العادي: {normal_time:.3f}s')
            
            if normal_time < 0.5:
                print('🏆 ممتاز! العادي سريع جداً!')
            elif normal_time < 1.0:
                print('✅ جيد! العادي سريع!')
            elif normal_time < 2.0:
                print('👍 مقبول!')
            else:
                print('⚠️  العادي بطيء')
        
        if ultra_time:
            print(f'⚡ التسديد الفائق: {ultra_time:.3f}s')
            
            if normal_time and ultra_time:
                improvement = ((normal_time - ultra_time) / normal_time) * 100
                print(f'📈 تحسين السرعة: {improvement:.1f}%')
        
        # التقييم النهائي
        print('\n🎯 التقييم النهائي:')
        
        best_time = min(filter(None, [normal_time, ultra_time]))
        if best_time < 0.3:
            print('🏆 ممتاز! سرعة استثنائية!')
        elif best_time < 0.5:
            print('🚀 ممتاز! سرعة فائقة!')
        elif best_time < 1.0:
            print('✅ جيد جداً!')
        elif best_time < 2.0:
            print('👍 مقبول!')
        else:
            print('⚠️  يحتاج تحسين أكثر')
    
    print('\n🎯 اختبار السرعة مكتمل!')
