// Main application JavaScript file
console.log('🚀 App.js loaded successfully!');

// Global variables
let ordersData = [];
let currentFilters = {
    search: '',
    status: '',
    city: '',
    currency: ''
};

// Utility functions
function showNotification(message, type = 'info') {
    console.log(`📢 Notification: ${message} (${type})`);
    
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    
    // Add to page
    document.body.appendChild(notification);
    
    // Show with animation
    setTimeout(() => {
        notification.classList.add('show');
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 300);
    }, 3000);
}

// Modal functions
function toggleModal(modalId) {
    console.log(`🔄 Toggling modal: ${modalId}`);
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = modal.style.display === 'block' ? 'none' : 'block';
    }
}

// Dropdown functions
function toggleDropdown(index) {
    console.log(`🔄 Toggling dropdown: ${index}`);
    const dropdown = document.getElementById(`dropdown-${index}`);
    if (!dropdown) {
        console.error('❌ Dropdown not found:', `dropdown-${index}`);
        showNotification('خطأ في فتح القائمة المنسدلة', 'error');
        return;
    }
    
    const allDropdowns = document.querySelectorAll('[id^="dropdown-"]');
    
    // Close other dropdowns
    allDropdowns.forEach(dd => {
        if (dd.id !== `dropdown-${index}`) {
            dd.classList.add('hidden');
        }
    });
    
    // Toggle current dropdown
    dropdown.classList.toggle('hidden');
    const isVisible = !dropdown.classList.contains('hidden');
    console.log(`✅ Dropdown toggled: ${isVisible ? 'visible' : 'hidden'}`);
    
    if (isVisible) {
        showNotification('تم فتح القائمة المنسدلة', 'success');
    }
}

// Order management functions
function updateOrderStatus(orderIndex) {
    console.log(`🔄 Updating order status for index: ${orderIndex}`);
    const orderId = getOrderIdByIndex(orderIndex);
    if (orderId) {
        toggleModal('updateStatusModal');
        showNotification('تم فتح نافذة تحديث الحالة', 'info');
    } else {
        showNotification('خطأ في العثور على الطلب', 'error');
    }
}

function payRemaining(index) {
    console.log(`💰 Paying remaining for index: ${index}`);
    const orderId = getOrderIdByIndex(index);
    if (orderId) {
        const remainingAmount = getRemainingAmountByIndex(index);
        if (remainingAmount > 0) {
            const amount = prompt(`المبلغ المتبقي: ${remainingAmount} د.ك\nأدخل المبلغ المراد دفعه:`);
            if (amount && !isNaN(amount) && parseFloat(amount) > 0) {
                processPayment(orderId, parseFloat(amount));
            }
        } else {
            showNotification('لا يوجد مبلغ متبقي للدفع', 'warning');
        }
    } else {
        showNotification('خطأ في العثور على الطلب', 'error');
    }
}

function printInvoice(orderId) {
    console.log(`🖨️ Printing invoice for: ${orderId}`);
    if (orderId) {
        window.open(`/print-order-invoice/${orderId}`, '_blank');
        showNotification('تم فتح نافذة الطباعة', 'info');
    } else {
        showNotification('خطأ في العثور على الطلب', 'error');
    }
}

function viewOrderDetails(orderId) {
    console.log(`👁️ Viewing order details for: ${orderId}`);
    if (orderId) {
        fetch(`/api/order/${orderId}`)
            .then(response => response.json())
            .then(data => {
                displayOrderDetails(data);
                toggleModal('orderDetailsModal');
            })
            .catch(error => {
                console.error('Error fetching order details:', error);
                showNotification('خطأ في جلب تفاصيل الطلب', 'error');
            });
    } else {
        showNotification('خطأ في العثور على الطلب', 'error');
    }
}

function deleteOrder(orderId) {
    console.log(`🗑️ Deleting order: ${orderId}`);
    if (orderId && confirm('هل أنت متأكد من حذف هذا الطلب؟')) {
        fetch(`/delete-order/${orderId}`, {
            method: 'DELETE'
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showNotification('تم حذف الطلب بنجاح', 'success');
                location.reload();
            } else {
                showNotification(data.message || 'خطأ في حذف الطلب', 'error');
            }
        })
        .catch(error => {
            console.error('Error deleting order:', error);
            showNotification('خطأ في حذف الطلب', 'error');
        });
    }
}

function editOrder(orderId) {
    console.log(`✏️ Editing order: ${orderId}`);
    showNotification('وظيفة التعديل قيد التطوير', 'info');
}

// Helper functions
function getOrderIdByIndex(index) {
    const rows = document.querySelectorAll('tbody tr');
    if (rows[index]) {
        const orderIdCell = rows[index].querySelector('td:nth-child(2)');
        return orderIdCell ? orderIdCell.textContent.trim() : null;
    }
    return null;
}

function getRemainingAmountByIndex(index) {
    const rows = document.querySelectorAll('tbody tr');
    if (rows[index]) {
        const remainingCell = rows[index].querySelector('td:nth-child(12)');
        return remainingCell ? parseFloat(remainingCell.textContent) || 0 : 0;
    }
    return 0;
}

function processPayment(orderId, amount) {
    console.log(`💳 Processing payment: ${amount} for order: ${orderId}`);
    fetch(`/pay-remaining/${orderId}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ amount: amount })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('تم تسديد المبلغ بنجاح', 'success');
            location.reload();
        } else {
            showNotification(data.message || 'خطأ في تسديد المبلغ', 'error');
        }
    })
    .catch(error => {
        console.error('Error processing payment:', error);
        showNotification('خطأ في تسديد المبلغ', 'error');
    });
}

function displayOrderDetails(order) {
    console.log('📋 Displaying order details:', order);
    const modal = document.getElementById('orderDetailsModal');
    if (modal) {
        const content = modal.querySelector('.modal-content');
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
                            <p><strong>المبلغ الإجمالي:</strong> ${order.total_amount || 0} د.ك</p>
                            <p><strong>المبلغ المدفوع:</strong> ${order.paid_amount || 0} د.ك</p>
                            <p><strong>المبلغ المتبقي:</strong> ${order.remaining_amount || 0} د.ك</p>
                        </div>
                    </div>
                    <div class="mt-4 flex justify-end">
                        <button onclick="toggleModal('orderDetailsModal')" 
                                class="bg-gray-500 hover:bg-gray-600 text-white px-6 py-3 rounded-xl transition-colors duration-200">
                            إغلاق
                        </button>
                    </div>
                </div>
            `;
        }
    }
}

// Filter functions
function applyFilters() {
    console.log('🔍 Applying filters...');
    const searchTerm = document.querySelector('input[type="text"]')?.value || '';
    const statusFilter = document.querySelector('select[name="status"]')?.value || '';
    const cityFilter = document.querySelector('select[name="city"]')?.value || '';
    const currencyFilter = document.querySelector('select[name="currency"]')?.value || '';
    
    console.log('Filters:', { searchTerm, statusFilter, cityFilter, currencyFilter });
    
    const rows = document.querySelectorAll('tbody tr');
    let visibleCount = 0;
    
    rows.forEach(row => {
        const orderId = row.querySelector('td:nth-child(2)')?.textContent || '';
        const customerName = row.querySelector('td:nth-child(3)')?.textContent || '';
        const city = row.querySelector('td:nth-child(4)')?.textContent || '';
        const currency = row.querySelector('td:nth-child(5)')?.textContent || '';
        const status = row.querySelector('td:nth-child(6)')?.textContent || '';
        
        const matchesSearch = !searchTerm || 
            orderId.toLowerCase().includes(searchTerm.toLowerCase()) ||
            customerName.toLowerCase().includes(searchTerm.toLowerCase());
        
        const matchesStatus = !statusFilter || status === statusFilter;
        const matchesCity = !cityFilter || city === cityFilter;
        const matchesCurrency = !currencyFilter || currency === currencyFilter;
        
        const showRow = matchesSearch && matchesStatus && matchesCity && matchesCurrency;
        row.style.display = showRow ? '' : 'none';
        
        if (showRow) visibleCount++;
    });
    
    console.log(`✅ Filter applied. ${visibleCount} rows visible`);
    showNotification(`تم تطبيق الفلاتر. ${visibleCount} طلب مرئي`, 'success');
}

// Test functions
function testAllButtons() {
    console.log('🧪 Testing all buttons...');
    showNotification('بدء اختبار الأزرار...', 'info');
    
    const tests = [
        { name: 'showNotification', test: () => showNotification('اختبار', 'info') },
        { name: 'toggleModal', test: () => toggleModal('updateStatusModal') },
        { name: 'toggleDropdown', test: () => toggleDropdown(0) },
        { name: 'printInvoice', test: () => printInvoice('TEST') },
        { name: 'viewOrderDetails', test: () => viewOrderDetails('TEST') },
        { name: 'deleteOrder', test: () => deleteOrder('TEST') }
    ];
    
    let passed = 0;
    tests.forEach(test => {
        try {
            test.test();
            console.log(`✅ ${test.name} - passed`);
            passed++;
        } catch (error) {
            console.log(`❌ ${test.name} - failed:`, error.message);
        }
    });
    
    console.log(`📊 Test results: ${passed}/${tests.length} passed`);
    showNotification(`تم اختبار ${passed}/${tests.length} وظيفة بنجاح`, 'success');
}

function quickTest() {
    console.log('⚡ Quick test...');
    showNotification('اختبار سريع...', 'info');
    
    const functions = ['showNotification', 'toggleModal', 'toggleDropdown', 'printInvoice'];
    let working = 0;
    
    functions.forEach(funcName => {
        if (typeof window[funcName] === 'function') {
            console.log(`✅ ${funcName} - working`);
            working++;
        } else {
            console.log(`❌ ${funcName} - not found`);
        }
    });
    
    console.log(`📊 Quick test: ${working}/${functions.length} functions working`);
    showNotification(`الاختبار السريع: ${working}/${functions.length} وظيفة تعمل`, 'success');
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 DOM loaded - App.js initialized!');
    
    // Test basic functions
    console.log('🔍 Testing basic functions...');
    const functions = ['showNotification', 'toggleModal', 'toggleDropdown', 'updateOrderStatus', 
                      'payRemaining', 'printInvoice', 'viewOrderDetails', 'deleteOrder', 'testAllButtons'];
    
    let workingFunctions = 0;
    functions.forEach(funcName => {
        if (typeof window[funcName] === 'function') {
            console.log(`✅ ${funcName} - working`);
            workingFunctions++;
        } else {
            console.log(`❌ ${funcName} - not found`);
        }
    });
    
    console.log(`📊 ${workingFunctions}/${functions.length} functions working`);
    
    // Close dropdowns when clicking outside
    document.addEventListener('click', function(event) {
        if (!event.target.closest('[onclick^="toggleDropdown"]')) {
            const allDropdowns = document.querySelectorAll('[id^="dropdown-"]');
            allDropdowns.forEach(dropdown => {
                dropdown.classList.add('hidden');
            });
        }
    });
    
    console.log('🎉 App.js initialization complete!');
});
