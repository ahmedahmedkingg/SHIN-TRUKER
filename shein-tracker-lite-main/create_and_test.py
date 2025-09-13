import requests
import time
import random
import string

print('🚀 إنشاء طلب واختبار سرعة التسديد...')
print('=' * 60)

def create_order():
    """إنشاء طلب جديد للاختبار"""
    # بيانات الطلب
    order_data = {
        "customer_name": "عميل اختبار السرعة",
        "phone_number": f"966{''.join(random.choices(string.digits, k=8))}",
        "city": "الرياض", 
        "cart_value_usd": "120.00",
        "shipping_cost": "20.00",
        "payment_type": "عربون",
        "down_payment": "60.00",
        "notes": "طلب اختبار سرعة التسديد"
    }
    
    try:
        print(f'📝 إنشاء طلب جديد للعميل: {order_data["customer_name"]}')
        
        # إرسال الطلب
        response = requests.post(
            'http://localhost:8000/add-order',
            data=order_data,
            allow_redirects=False,
            timeout=10
        )
        
        print(f'📊 استجابة إنشاء الطلب: {response.status_code}')
        
        if response.status_code in [200, 303]:
            print('✅ تم إنشاء الطلب بنجاح!')
            return True
        else:
            print(f'❌ فشل في إنشاء الطلب: {response.text}')
            return False
            
    except Exception as e:
        print(f'❌ خطأ في إنشاء الطلب: {e}')
        return False

def get_dashboard_content():
    """الحصول على محتوى الداشبورد لاستخراج معرفات الطلبات"""
    try:
        response = requests.get('http://localhost:8000/')
        if response.status_code == 200:
            content = response.text
            # البحث عن معرفات الطلبات في HTML
            import re
            order_ids = re.findall(r'ORD-\d{8}-\d{4}', content)
            return list(set(order_ids))  # إزالة المكررات
        return []
    except:
        return []

def test_payment_performance(order_id):
    """اختبار أداء التسديد"""
    print(f'\n💰 اختبار سرعة التسديد للطلب: {order_id}')
    
    times = []
    
    # تشغيل 5 اختبارات
    for i in range(5):
        try:
            start_time = time.time()
            
            response = requests.post(
                f'http://localhost:8000/pay-remaining/{order_id}',
                json={
                    'amount': 0.50,  # نصف دولار
                    'notes': f'اختبار سرعة رقم {i+1}'
                },
                timeout=15
            )
            
            duration = time.time() - start_time
            times.append(duration)
            
            print(f'  🧪 اختبار {i+1}: {duration:.3f}s - ', end='')
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print(f'✅ نجح - متبقي: ${result.get("remaining", 0):.2f}')
                else:
                    print(f'❌ فشل: {result.get("message")}')
                    if 'غير موجود' in result.get("message", ""):
                        return None
            else:
                print(f'❌ خطأ خادم: {response.status_code}')
                return None
                
        except Exception as e:
            print(f'❌ خطأ: {e}')
            return None
    
    return times

# تشغيل الاختبار
if __name__ == '__main__':
    # إنشاء طلب جديد
    if create_order():
        print('\n⏳ انتظار قصير لمعالجة الطلب...')
        time.sleep(2)
        
        # الحصول على معرفات الطلبات
        order_ids = get_dashboard_content()
        
        if order_ids:
            print(f'\n📋 تم العثور على {len(order_ids)} طلب(ات)')
            
            # اختبار آخر طلب (الأحدث)
            latest_order = order_ids[0]
            times = test_payment_performance(latest_order)
            
            if times:
                # تحليل النتائج
                avg_time = sum(times) / len(times)
                min_time = min(times)
                max_time = max(times)
                
                print(f'\n📊 تحليل الأداء:')
                print(f'⚡ أسرع وقت: {min_time:.3f} ثانية')
                print(f'🐌 أبطأ وقت: {max_time:.3f} ثانية')
                print(f'📈 متوسط الوقت: {avg_time:.3f} ثانية')
                
                print(f'\n🎯 التقييم النهائي:')
                if avg_time < 0.5:
                    print('🏆 ممتاز! سرعة فائقة!')
                elif avg_time < 1.0:
                    print('✅ جيد جداً! سريع!')
                elif avg_time < 2.0:
                    print('👍 مقبول!')
                else:
                    print('⚠️  لا يزال بطيء - يحتاج تحسين')
                
                # مقارنة مع الأداء السابق
                old_time = 36.0
                improvement = ((old_time - avg_time) / old_time) * 100
                print(f'📊 التحسن: {improvement:.1f}% أسرع من قبل')
                
            else:
                print('❌ فشل في اختبار التسديد')
        else:
            print('❌ لم يتم العثور على طلبات')
    else:
        print('❌ فشل في إنشاء الطلب')
    
    print('\n🎯 اختبار الأداء مكتمل!')
