import requests
import time

print('⚡ اختبار سرعة التسديد المباشر...')
print('=' * 50)

# اختبار الاتصال أولاً
try:
    response = requests.get('http://localhost:8000/health', timeout=5)
    print(f'✅ النظام متصل: {response.status_code}')
except:
    print('❌ النظام غير متصل')
    exit(1)

# معرفات طلبات للاختبار
test_orders = [
    'ORD-20250909-0001',
    'ORD-20250909-0002', 
    'ORD-20250909-0003',
    'ORD-20250909-0345',
    'ORD-20250909-0506'
]

print('\n🧪 اختبار عدة طلبات...')

for order_id in test_orders:
    print(f'\n💰 اختبار الطلب: {order_id}')
    
    try:
        start_time = time.time()
        
        response = requests.post(
            f'http://localhost:8000/pay-remaining/{order_id}',
            json={
                'amount': 0.01,  # مبلغ صغير
                'notes': f'اختبار سرعة {order_id}'
            },
            timeout=10
        )
        
        duration = time.time() - start_time
        
        print(f'⏱️  الوقت: {duration:.3f}s | الحالة: {response.status_code}')
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print(f'✅ نجح | متبقي: ${result.get("remaining", 0):.2f}')
                
                # إذا نجح، فهذا يعني أن الطلب موجود
                print('\n🎯 تم العثور على طلب صالح!')
                
                # اختبار عدة مرات للحصول على متوسط
                times = []
                print('📊 اختبار متعدد...')
                
                for i in range(3):
                    start = time.time()
                    test_response = requests.post(
                        f'http://localhost:8000/pay-remaining/{order_id}',
                        json={'amount': 0.01, 'notes': f'اختبار {i+1}'},
                        timeout=10
                    )
                    test_duration = time.time() - start
                    times.append(test_duration)
                    print(f'  المحاولة {i+1}: {test_duration:.3f}s')
                
                avg_time = sum(times) / len(times)
                print(f'\n📈 متوسط الوقت: {avg_time:.3f} ثانية')
                
                if avg_time < 0.5:
                    print('🏆 ممتاز! سرعة فائقة!')
                elif avg_time < 1.0:
                    print('✅ جيد جداً! سريع!')
                elif avg_time < 2.0:
                    print('👍 مقبول!')
                else:
                    print('⚠️  لا يزال بطيء')
                
                break
            else:
                print(f'❌ فشل: {result.get("message")}')
        else:
            print(f'❌ خطأ خادم: {response.status_code}')
            
    except Exception as e:
        print(f'❌ خطأ: {e}')

print('\n🎯 اختبار السرعة مكتمل!')
