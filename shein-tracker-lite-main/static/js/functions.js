// Dashboard Functions
console.log('🚀 Loading dashboard functions...');

// وظيفة عرض الإشعارات
function showNotification(message, type = 'info') {
    console.log(`📢 Notification: ${message} (${type})`);
    
    // إنشاء عنصر الإشعار المحسن
    const notification = document.createElement('div');
    notification.className = `fixed top-4 right-4 z-50 px-6 py-4 rounded-xl shadow-2xl text-white font-semibold transform transition-all duration-500 translate-x-full flex items-center gap-3 max-w-sm ${
        type === 'success' ? 'bg-gradient-to-r from-green-500 to-green-600' :
        type === 'error' ? 'bg-gradient-to-r from-red-500 to-red-600' :
        type === 'warning' ? 'bg-gradient-to-r from-yellow-500 to-orange-500' :
        'bg-gradient-to-r from-blue-500 to-blue-600'
    }`;
    
    // إضافة أيقونة حسب نوع الإشعار
    let icon = '';
    switch(type) {
        case 'success':
            icon = '<i class="fas fa-check-circle text-xl"></i>';
            break;
        case 'error':
            icon = '<i class="fas fa-exclamation-circle text-xl"></i>';
            break;
        case 'warning':
            icon = '<i class="fas fa-exclamation-triangle text-xl"></i>';
            break;
        default:
            icon = '<i class="fas fa-info-circle text-xl"></i>';
    }
    
    notification.innerHTML = `${icon}<span>${message}</span>`;
    
    // إضافة الإشعار إلى الصفحة
    document.body.appendChild(notification);
    
    // إظهار الإشعار مع تأثير
    setTimeout(() => {
        notification.classList.remove('translate-x-full');
    }, 100);
    
    // إزالة الإشعار بعد 4 ثوان
    setTimeout(() => {
        notification.classList.add('translate-x-full');
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 500);
    }, 4000);
}

// إظهار/إخفاء Modal
function toggleModal(modalId) {
    console.log(`🔄 Toggling modal: ${modalId}`);
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = modal.style.display === 'block' ? 'none' : 'block';
    }
}

// تبديل القائمة المنسدلة
function toggleDropdown(index) {
    try {
        console.log('🔄 toggleDropdown called with index:', index);
        const dropdown = document.getElementById(`dropdown-${index}`);
        if (!dropdown) {
            console.error('❌ Dropdown not found:', `dropdown-${index}`);
            showNotification('خطأ في فتح القائمة المنسدلة', 'error');
            return;
        }
        
        const allDropdowns = document.querySelectorAll('[id^="dropdown-"]');
        console.log('📋 Found dropdowns:', allDropdowns.length);
        
        // إغلاق جميع القوائم المنسدلة الأخرى
        allDropdowns.forEach(dd => {
            if (dd.id !== `dropdown-${index}`) {
                dd.classList.add('hidden');
            }
        });
        
        // تبديل القائمة الحالية
        dropdown.classList.toggle('hidden');
        const isVisible = !dropdown.classList.contains('hidden');
        console.log('✅ Dropdown toggled:', isVisible ? 'visible' : 'hidden');
        
        if (isVisible) {
            showNotification('تم فتح القائمة المنسدلة', 'success');
        }
    } catch (error) {
        console.error('❌ Error in toggleDropdown:', error);
        showNotification('خطأ في فتح القائمة المنسدلة', 'error');
    }
}

// تحديث حالة الطلب
function updateOrderStatus(orderIndex) {
    try {
        console.log('updateOrderStatus called with index:', orderIndex);
        const orderIdElement = document.querySelector(`tbody tr:nth-child(${orderIndex + 1}) td:first-child span`);
        if (!orderIdElement) {
            console.error('Order ID element not found for index:', orderIndex);
            showNotification('لم يتم العثور على رقم الطلب', 'error');
            return;
        }
        
        const orderId = orderIdElement.textContent.trim();
        console.log('Found order ID:', orderId);
        window.currentOrderId = orderId;
        toggleModal('updateStatusModal');
    } catch (error) {
        console.error('Error in updateOrderStatus:', error);
        showNotification('خطأ في فتح نافذة التحديث', 'error');
    }
}

// تسديد المبلغ المتبقي
async function payRemaining(index) {
    try {
        console.log('💳 payRemaining called with index:', index);
        console.log('📊 Total rows in tbody:', document.querySelectorAll('tbody tr').length);
        
        const orderIdElement = document.querySelector(`tbody tr:nth-child(${index + 1}) td:first-child span`);
        if (!orderIdElement) {
            console.error('❌ Order ID element not found for index:', index);
            showNotification('لم يتم العثور على رقم الطلب', 'error');
            return;
        }
        
        const orderId = orderIdElement.textContent.trim();
        console.log('✅ Found order ID:', orderId);
        
        // جلب تفاصيل الطلب من API
        try {
            console.log('🌐 Fetching order details from API...');
            const response = await fetch(`/api/order/${orderId}`);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const orderData = await response.json();
            console.log('📋 Order data received:', orderData);
            
            // التحقق من وجود مبلغ متبقي
            if (!orderData.remaining_amount || orderData.remaining_amount <= 0) {
                showNotification('لا يوجد مبلغ متبقي للدفع', 'warning');
                return;
            }
            
            // ملء modal التسديد
            document.getElementById('paymentOrderId').textContent = orderData.order_id;
            document.getElementById('paymentCustomerName').textContent = orderData.customer_name;
            document.getElementById('paymentTotalAmount').textContent = `${orderData.total_cost} ${orderData.currency}`;
            document.getElementById('paymentPaidAmount').textContent = `${orderData.down_payment} ${orderData.currency}`;
            document.getElementById('paymentRemainingAmount').textContent = `${orderData.remaining_amount} ${orderData.currency}`;
            
            // تعيين الحد الأقصى للمبلغ
            const paymentAmountInput = document.getElementById('paymentAmount');
            paymentAmountInput.max = orderData.remaining_amount;
            paymentAmountInput.value = orderData.remaining_amount;
            
            // إظهار modal التسديد
            console.log('🎯 Opening payment modal...');
            toggleModal('paymentModal');
            
        } catch (error) {
            console.error('❌ Error fetching order details:', error);
            showNotification('خطأ في جلب تفاصيل الطلب', 'error');
        }
        
    } catch (error) {
        console.error('❌ Error in payRemaining:', error);
        showNotification('خطأ في معالجة الدفع', 'error');
    }
}

// طباعة الفاتورة
async function printInvoice(orderId) {
    try {
        console.log('printInvoice called with orderId:', orderId);
        if (!orderId) {
            console.error('Order ID is empty or undefined');
            showNotification('رقم الطلب غير صحيح', 'error');
            return;
        }
        
        // مزامنة البيانات أولاً
        console.log('🔄 Syncing data before printing...');
        try {
            const syncResponse = await fetch(`/sync-order-payments/${orderId}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                }
            });
            const syncResult = await syncResponse.json();
            if (syncResult.success) {
                console.log('✅ Data synced successfully');
            }
        } catch (syncError) {
            console.warn('⚠️ Sync failed, proceeding with print:', syncError);
        }
        
        window.open(`/print-order-invoice/${orderId}`, '_blank');
        showNotification('تم فتح نافذة الطباعة', 'info');
    } catch (error) {
        console.error('Error in printInvoice:', error);
        showNotification('خطأ في فتح نافذة الطباعة', 'error');
    }
}

// عرض تفاصيل الطلب
async function viewOrderDetails(orderId) {
    try {
        console.log('viewOrderDetails called with orderId:', orderId);
        if (!orderId) {
            console.error('Order ID is empty or undefined');
            showNotification('رقم الطلب غير صحيح', 'error');
            return;
        }
        
        console.log('جلب تفاصيل الطلب:', orderId);
        const response = await fetch(`/api/order/${orderId}`);
        
        if (!response.ok) {
            const errorData = await response.json();
            console.error('خطأ في الاستجابة:', errorData);
            showNotification(`خطأ في جلب تفاصيل الطلب: ${errorData.detail || 'خطأ غير معروف'}`, 'error');
            return;
        }
        
        const order = await response.json();
        console.log('بيانات الطلب:', order);
        
        displayOrderDetails(order);
        toggleModal('orderDetailsModal');
        
    } catch (error) {
        console.error('Error in viewOrderDetails:', error);
        showNotification('خطأ في جلب تفاصيل الطلب', 'error');
    }
}

// عرض تفاصيل الطلب في modal
function displayOrderDetails(order) {
    console.log('📋 Displaying order details:', order);
    const modal = document.getElementById('orderDetailsModal');
    if (modal) {
        const content = modal.querySelector('#orderDetailsContent');
        if (content) {
            content.innerHTML = `
                <div class="bg-white rounded-lg p-6">
                    <h2 class="text-2xl font-bold mb-4 text-gray-800">تفاصيل الطلب</h2>
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <div class="bg-gray-50 p-4 rounded-lg">
                            <h3 class="font-semibold text-gray-700 mb-2">معلومات الطلب</h3>
                            <p><strong>رقم الطلب:</strong> ${order.order_id || 'غير محدد'}</p>
                            <p><strong>العميل:</strong> ${order.customer_name || 'غير محدد'}</p>
                            <p><strong>المدينة:</strong> ${order.city || 'غير محدد'}</p>
                            <p><strong>العملة:</strong> ${order.currency || 'غير محدد'}</p>
                        </div>
                        <div class="bg-gray-50 p-4 rounded-lg">
                            <h3 class="font-semibold text-gray-700 mb-2">المبالغ</h3>
                            <p><strong>المبلغ الإجمالي:</strong> ${order.total_cost || 0} ${order.currency || ''}</p>
                            <p><strong>المبلغ المدفوع:</strong> ${order.down_payment || 0} ${order.currency || ''}</p>
                            <p><strong>المبلغ المتبقي:</strong> ${order.remaining_amount || 0} ${order.currency || ''}</p>
                        </div>
                    </div>
                </div>
            `;
        }
    }
}

// حذف الطلب
async function deleteOrder(orderId) {
    try {
        console.log('deleteOrder called with orderId:', orderId);
        if (!orderId) {
            console.error('Order ID is empty or undefined');
            showNotification('رقم الطلب غير صحيح', 'error');
            return;
        }
        
        if (confirm('هل أنت متأكد من حذف هذا الطلب؟ لا يمكن التراجع عن هذا الإجراء.')) {
            try {
                console.log('Attempting to delete order:', orderId);
                let response = await fetch(`/delete-order/${orderId}`, {
                    method: 'DELETE'
                });
            
                // إذا فشل، جرب الحذف باستخدام ID الرقمي
                if (!response.ok) {
                    console.log('محاولة الحذف باستخدام ID الرقمي...');
                    response = await fetch(`/delete-order-by-id/${orderId}`, {
                        method: 'DELETE'
                    });
                }
                
                const result = await response.json();
                
                if (response.ok) {
                    showNotification('تم حذف الطلب بنجاح', 'success');
                    setTimeout(() => location.reload(), 1000);
                } else {
                    showNotification(result.detail || 'خطأ في حذف الطلب', 'error');
                }
            } catch (error) {
                console.error('Error:', error);
                showNotification('خطأ في الاتصال بالخادم', 'error');
            }
        }
    } catch (error) {
        console.error('Error in deleteOrder:', error);
        showNotification('خطأ في معالجة الحذف', 'error');
    }
}

// تعديل الطلب
async function editOrder(orderId) {
    try {
        console.log('editOrder called with orderId:', orderId);
        if (!orderId) {
            console.error('Order ID is empty or undefined');
            showNotification('رقم الطلب غير صحيح', 'error');
            return;
        }
        
        // جلب تفاصيل الطلب من API
        console.log('جلب تفاصيل الطلب للتعديل:', orderId);
        const response = await fetch(`/api/order/${orderId}`);
        
        if (!response.ok) {
            const errorData = await response.json();
            console.error('خطأ في الاستجابة:', errorData);
            showNotification(`خطأ في جلب تفاصيل الطلب: ${errorData.detail || 'خطأ غير معروف'}`, 'error');
            return;
        }
        
        const order = await response.json();
        console.log('بيانات الطلب للتعديل:', order);
        
        // ملء form التعديل
        document.getElementById('editCustomerName').value = order.customer_name || '';
        document.getElementById('editPhoneNumber').value = order.phone_number || '';
        document.getElementById('editCity').value = order.city || '';
        document.getElementById('editCurrency').value = order.currency || 'USD';
        document.getElementById('editCartValue').value = order.cart_value_usd || 0;
        document.getElementById('editShippingCost').value = order.shipping_cost || 0;
        document.getElementById('editItemCount').value = order.item_count || 1;
        document.getElementById('editPaymentType').value = order.payment_type || 'cash';
        document.getElementById('editDownPayment').value = order.down_payment || 0;
        document.getElementById('editTrackingNumber').value = order.tracking_number || '';
        document.getElementById('editNotes').value = order.notes || '';
        
        // حفظ order_id للاستخدام في form submission
        window.currentEditOrderId = orderId;
        
        // إظهار modal التعديل
        console.log('🎯 Opening edit modal...');
        toggleModal('editOrderModal');
        
    } catch (error) {
        console.error('Error in editOrder:', error);
        showNotification('خطأ في جلب تفاصيل الطلب', 'error');
    }
}


// تطبيق الفلاتر
function applyFilters() {
    const searchTerm = document.getElementById('searchInput').value;
    const cityFilter = document.getElementById('cityFilter').value;
    const currencyFilter = document.getElementById('currencyFilter').value;
    const statusFilter = document.getElementById('statusFilter').value;
    
    // تطبيق الفلاتر على الجدول
    const rows = document.querySelectorAll('tbody tr');
    
    rows.forEach(row => {
        let showRow = true;
        
        // فلترة البحث
        if (searchTerm) {
            const text = row.textContent.toLowerCase();
            if (!text.includes(searchTerm.toLowerCase())) {
                showRow = false;
            }
        }
        
        // فلترة المدينة
        if (cityFilter) {
            const city = row.cells[2].textContent.trim();
            if (city !== cityFilter) {
                showRow = false;
            }
        }
        
        // فلترة العملة
        if (currencyFilter) {
            const currency = row.cells[5].textContent.trim();
            if (currency !== currencyFilter) {
                showRow = false;
            }
        }
        
        // فلترة الحالة
        if (statusFilter) {
            const status = row.cells[6].textContent.trim();
            if (!status.includes(statusFilter)) {
                showRow = false;
            }
        }
        
        row.style.display = showRow ? '' : 'none';
    });
}

console.log('✅ Dashboard functions loaded successfully!');
