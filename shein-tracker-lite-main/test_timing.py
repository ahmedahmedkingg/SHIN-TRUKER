import requests
import time

print('🧪 اختبار سرعة التسديد مع Timing Logs...')

# انتظار بدء النظام
time.sleep(3)

try:
    # اختبار تسديد واحد
    print('📤 إرسال طلب التسديد...')
    response = requests.post(
        'http://localhost:8000/pay-remaining/ORD-20250909-0608',
        json={'amount': 0.10, 'notes': 'اختبار timing'},
        timeout=15
    )

    print(f'📊 Status: {response.status_code}')
    if response.status_code == 200:
        result = response.json()
        print(f'✅ Success: {result.get("success")}')
        print(f'💬 Message: {result.get("message")}')
        print(f'💰 Remaining: ${result.get("remaining", 0):.2f}')
    else:
        print(f'❌ Error: {response.text}')

except Exception as e:
    print(f'❌ Exception: {e}')

print('\n🎯 تحقق من logs النظام لرؤية التفاصيل!')
