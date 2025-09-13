import requests
import time

print('⚡ اختبار التسديد فائق السرعة...')
print('=' * 50)

def test_ultra_fast_payment():
    """اختبار endpoint فائق السرعة"""
    order_id = 'ORD-20250909-0608'
    
    # قياس الوقت الإجمالي
    start_total = time.time()
    
    try:
        response = requests.post(
            f'http://localhost:8000/ultra-fast-pay/{order_id}',
            json={
                'amount': 0.25,
                'notes': 'اختبار السرعة الفائقة'
            },
            timeout=10
        )
        
        total_time = time.time() - start_total
        
        print(f'⏱️  الوقت الإجمالي: {total_time:.3f} ثانية')
        print(f'📊 حالة الاستجابة: {response.status_code}')
        
        if response.status_code == 200:
            result = response.json()
            print(f'✅ النجاح: {result.get("success")}')
            print(f'💬 الرسالة: {result.get("message")}')
            print(f'💰 المتبقي: ${result.get("remaining", 0):.2f}')
            print(f'💵 إجمالي المدفوع: ${result.get("total_paid", 0):.2f}')
            print(f'⚡ وقت الخادم: {result.get("execution_time", "غير محدد")}')
            
            return total_time
        else:
            print(f'❌ خطأ: {response.text}')
            return None
            
    except Exception as e:
        print(f'❌ استثناء: {e}')
        return None

def test_multiple_ultra_fast():
    """اختبار متعدد للسرعة الفائقة"""
    print('\n🧪 اختبار متعدد (5 مرات)...')
    
    times = []
    for i in range(5):
        print(f'\n📋 الاختبار {i+1}:')
        time_taken = test_ultra_fast_payment()
        if time_taken:
            times.append(time_taken)
        
        # انتظار قصير بين الاختبارات
        if i < 4:
            time.sleep(0.5)
    
    if times:
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        
        print(f'\n📈 تحليل الأداء:')
        print(f'⚡ أسرع: {min_time:.3f}s')
        print(f'🐌 أبطأ: {max_time:.3f}s')
        print(f'📊 متوسط: {avg_time:.3f}s')
        
        print(f'\n🎯 التقييم:')
        if avg_time < 0.3:
            print('🏆 رائع! سرعة استثنائية!')
        elif avg_time < 0.5:
            print('🚀 ممتاز! سرعة فائقة!')
        elif avg_time < 1.0:
            print('✅ جيد جداً! سريع!')
        else:
            print('⚠️  يحتاج تحسين')
        
        return avg_time
    
    return None

if __name__ == '__main__':
    # اختبار واحد
    print('🎯 اختبار واحد:')
    single_time = test_ultra_fast_payment()
    
    # اختبار متعدد
    avg_time = test_multiple_ultra_fast()
    
    if avg_time:
        # مقارنة مع الأداء السابق
        old_time = 8.450  # الوقت السابق
        improvement = ((old_time - avg_time) / old_time) * 100
        print(f'\n🎊 التحسن الإجمالي: {improvement:.1f}% أسرع!')
    
    print('\n🎯 اختبار السرعة الفائقة مكتمل!')
