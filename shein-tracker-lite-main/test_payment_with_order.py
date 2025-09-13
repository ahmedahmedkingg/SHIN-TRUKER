import requests
import time
import json

print('⚡ إنشاء طلب جديد واختبار سرعة التسديد...')
print('=' * 60)

def create_test_order():
    """إنشاء طلب للاختبار"""
    try:
        order_data = {
            "customer_name": "اختبار السرعة",
            "phone_number": "1234567890",
            "city": "الرياض",
            "cart_value_usd": "100.00",
            "shipping_cost": "15.00",
            "payment_type": "عربون",
            "down_payment": "50.00",
            "notes": "طلب اختبار السرعة"
        }
        
        print('📝 إنشاء طلب جديد...')
        response = requests.post('http://localhost:8000/add-order', data=order_data)
        
        if response.status_code in [200, 303]:
            print('✅ تم إنشاء الطلب بنجاح')
            return True
        else:
            print(f'❌ فشل في إنشاء الطلب: {response.status_code}')
            return False
            
    except Exception as e:
        print(f'❌ خطأ في إنشاء الطلب: {e}')
        return False

def get_latest_order():
    """الحصول على آخر طلب"""
    try:
        response = requests.get('http://localhost:8000/api/orders', timeout=5)
        if response.status_code == 200:
            orders = response.json()
            if orders:
                # البحث عن طلب له مبلغ متبقي
                for order in orders:
                    if order.get('remaining_amount', 0) > 0:
                        return order['order_id']
                # إذا لم نجد، نأخذ أول طلب
                return orders[0]['order_id']
        return None
    except:
        return None

def test_payment_speed(order_id):
    """اختبار سرعة التسديد"""
    try:
        print(f'💰 اختبار التسديد للطلب: {order_id}')
        
        # قياس الوقت
        start_time = time.time()
        
        # إرسال طلب التسديد
        response = requests.post(
            f'http://localhost:8000/pay-remaining/{order_id}',
            json={
                'amount': 5.0,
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
            else:
                print(f'❌ فشل التسديد: {result.get("message")}')
        
        # تقييم السرعة
        print('\n🚀 تقييم السرعة:')
        if duration < 0.5:
            print('🏆 ممتاز! سرعة فائقة')
        elif duration < 1.0:
            print('✅ جيد جداً! سريع')
        elif duration < 2.0:
            print('👍 جيد! مقبول')
        else:
            print('⚠️  لا يزال بطيء')
            
        return duration
        
    except Exception as e:
        print(f'❌ خطأ: {e}')
        return None

if __name__ == '__main__':
    # إنشاء طلب أو الحصول على طلب موجود
    success = create_test_order()
    time.sleep(1)  # انتظار قصير
    
    # الحصول على ID الطلب
    order_id = get_latest_order()
    
    if order_id:
        print(f'\n🎯 سيتم اختبار الطلب: {order_id}')
        duration = test_payment_speed(order_id)
        
        if duration:
            print(f'\n📈 النتيجة النهائية: {duration:.3f} ثانية')
            if duration < 1.0:
                print('🎊 التحسين نجح! التسديد أصبح سريعاً!')
            else:
                print('⚠️  يحتاج مزيد من التحسين')
    else:
        print('❌ لم يتم العثور على طلبات للاختبار')
    
    print('\n🎯 الاختبار مكتمل!')
