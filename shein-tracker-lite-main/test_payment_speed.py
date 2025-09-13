import requests
import time
import json

print('⚡ اختبار سرعة التسديد المحسن...')
print('=' * 50)

# بيانات الاختبار
test_order_id = 'ORD-20250909-0506'
test_amount = 0.01  # مبلغ صغير للاختبار

def test_payment_speed():
    """اختبار سرعة التسديد"""
    try:
        # قياس الوقت
        start_time = time.time()
        
        # إرسال طلب التسديد
        response = requests.post(
            f'http://localhost:8000/pay-remaining/{test_order_id}',
            json={
                'amount': test_amount,
                'notes': 'اختبار سرعة محسن'
            },
            timeout=10
        )
        
        end_time = time.time()
        duration = end_time - start_time
        
        print(f'⏱️  وقت التسديد: {duration:.3f} ثانية')
        print(f'📊 استجابة الخادم: {response.status_code}')
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print(f'✅ نجح التسديد: {result.get("message")}')
                print(f'💰 المبلغ المتبقي: ${result.get("remaining", 0):.2f}')
                print(f'💵 إجمالي المدفوع: ${result.get("total_paid", 0):.2f}')
            else:
                print(f'❌ فشل التسديد: {result.get("message")}')
        else:
            print(f'❌ خطأ في الخادم: {response.text}')
        
        # تقييم السرعة
        print('\n🚀 تقييم السرعة:')
        if duration < 0.5:
            print('🏆 ممتاز! سرعة فائقة (أقل من 0.5 ثانية)')
        elif duration < 1.0:
            print('✅ جيد جداً! سريع (أقل من ثانية)')
        elif duration < 2.0:
            print('👍 جيد! مقبول (أقل من ثانيتين)')
        else:
            print('⚠️  لا يزال بطيء (أكثر من ثانيتين)')
            
        return duration
        
    except requests.exceptions.ConnectionError:
        print('❌ خطأ: لا يمكن الاتصال بالخادم')
        print('تأكد من تشغيل النظام على http://localhost:8000')
        return None
    except Exception as e:
        print(f'❌ خطأ غير متوقع: {e}')
        return None

if __name__ == '__main__':
    # تشغيل الاختبار
    duration = test_payment_speed()
    
    if duration:
        print(f'\n📈 النتيجة النهائية: {duration:.3f} ثانية')
        
        # مقارنة مع الأداء السابق
        old_time = 36.0  # الوقت السابق
        improvement = ((old_time - duration) / old_time) * 100
        print(f'📊 التحسن: {improvement:.1f}% أسرع من قبل')
    
    print('\n🎯 الاختبار مكتمل!')
