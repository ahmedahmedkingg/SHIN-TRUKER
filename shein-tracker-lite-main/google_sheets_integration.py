#!/usr/bin/env python3
"""
تكامل Google Sheets مع نظام إدارة الطلبات
Google Sheets Integration for Order Management System
"""

import gspread
import sqlite3
import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from oauth2client.service_account import ServiceAccountCredentials

class GoogleSheetsManager:
    """مدير تكامل Google Sheets"""
    
    def __init__(self, credentials_file: str = "google_credentials.json"):
        """تهيئة مدير Google Sheets"""
        self.credentials_file = credentials_file
        self.client = None
        self.scope = [
            'https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive'
        ]
        
    def authenticate(self) -> bool:
        """التحقق من صحة الاعتماد"""
        try:
            if not os.path.exists(self.credentials_file):
                print(f"❌ ملف الاعتماد غير موجود: {self.credentials_file}")
                return False
                
            creds = ServiceAccountCredentials.from_json_keyfile_name(
                self.credentials_file, 
                self.scope
            )
            self.client = gspread.authorize(creds)
            print("✅ تم التحقق من Google Sheets بنجاح")
            return True
            
        except Exception as e:
            print(f"❌ خطأ في التحقق من Google Sheets: {e}")
            return False
    
    def create_or_get_spreadsheet(self, title: str, share_email: Optional[str] = None) -> Optional[gspread.Spreadsheet]:
        """إنشاء أو الحصول على جدول بيانات"""
        try:
            if not self.client:
                if not self.authenticate():
                    return None
            
            # محاولة فتح الجدول الموجود
            try:
                spreadsheet = self.client.open(title)
                print(f"✅ تم العثور على الجدول: {title}")
                return spreadsheet
            except gspread.SpreadsheetNotFound:
                pass
            
            # إنشاء جدول جديد
            spreadsheet = self.client.create(title)
            print(f"✅ تم إنشاء جدول جديد: {title}")
            
            # مشاركة الجدول إذا تم توفير إيميل
            if share_email:
                try:
                    spreadsheet.share(share_email, perm_type='user', role='writer')
                    print(f"✅ تم مشاركة الجدول مع: {share_email}")
                except Exception as e:
                    print(f"⚠️ تحذير في المشاركة: {e}")
            
            return spreadsheet
            
        except Exception as e:
            print(f"❌ خطأ في إنشاء/فتح الجدول: {e}")
            return None
    
    def export_orders_to_sheets(self, spreadsheet_title: str = "Shein Tracker - Orders", share_email: Optional[str] = None) -> Dict:
        """تصدير الطلبات إلى Google Sheets"""
        try:
            # الحصول على البيانات من قاعدة البيانات
            conn = sqlite3.connect('shein_orders_final.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT 
                    o.order_id,
                    o.customer_name,
                    o.phone_number,
                    o.address,
                    o.cart_value_usd,
                    o.shipping_cost,
                    o.total_cost,
                    o.payment_status,
                    o.down_payment,
                    o.remaining_amount,
                    o.status,
                    o.tracking_number,
                    o.notes,
                    o.created_at,
                    COALESCE(p.payment_method, '') as payment_method,
                    COALESCE(p.payment_date, '') as payment_date
                FROM orders o
                LEFT JOIN payments p ON o.order_id = p.order_id
                ORDER BY o.created_at DESC
            ''')
            
            orders_data = cursor.fetchall()
            conn.close()
            
            if not orders_data:
                return {"success": False, "message": "لا توجد طلبات للتصدير"}
            
            # إنشاء أو فتح الجدول
            spreadsheet = self.create_or_get_spreadsheet(spreadsheet_title, share_email)
            if not spreadsheet:
                return {"success": False, "message": "فشل في إنشاء جدول Google Sheets"}
            
            # إعداد ورقة العمل
            try:
                worksheet = spreadsheet.sheet1
                worksheet.clear()
            except:
                worksheet = spreadsheet.add_worksheet(title="Orders", rows="1000", cols="20")
            
            # إعداد العناوين
            headers = [
                "رقم الطلب", "اسم العميل", "رقم الهاتف", "العنوان",
                "قيمة السلة (USD)", "رسوم الشحن", "الإجمالي", "حالة الدفع",
                "المبلغ المدفوع", "المبلغ المتبقي", "حالة الطلب", "رقم التتبع",
                "ملاحظات", "تاريخ الإنشاء", "طريقة الدفع", "تاريخ الدفع"
            ]
            
            # كتابة العناوين
            worksheet.insert_row(headers, 1)
            
            # تنسيق العناوين
            worksheet.format('A1:P1', {
                "backgroundColor": {"red": 0.2, "green": 0.4, "blue": 0.8},
                "textFormat": {"foregroundColor": {"red": 1, "green": 1, "blue": 1}, "bold": True},
                "horizontalAlignment": "CENTER"
            })
            
            # كتابة البيانات
            rows_data = []
            for order in orders_data:
                row = [str(cell) if cell is not None else "" for cell in order]
                rows_data.append(row)
            
            if rows_data:
                worksheet.insert_rows(rows_data, 2)
            
            # تنسيق الأعمدة
            worksheet.format('A:P', {"textFormat": {"fontFamily": "Arial"}})
            worksheet.format('E:J', {"numberFormat": {"type": "CURRENCY", "pattern": "$#,##0.00"}})
            
            # ضبط عرض الأعمدة
            worksheet.columns_auto_resize(0, 15)
            
            spreadsheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet.id}"
            
            return {
                "success": True,
                "message": f"تم تصدير {len(orders_data)} طلب إلى Google Sheets بنجاح",
                "spreadsheet_url": spreadsheet_url,
                "spreadsheet_id": spreadsheet.id,
                "records_count": len(orders_data)
            }
            
        except Exception as e:
            print(f"❌ خطأ في تصدير الطلبات: {e}")
            return {"success": False, "message": f"خطأ في التصدير: {str(e)}"}
    
    def export_customers_to_sheets(self, spreadsheet_title: str = "Shein Tracker - Customers", share_email: Optional[str] = None) -> Dict:
        """تصدير العملاء إلى Google Sheets"""
        try:
            # الحصول على بيانات العملاء
            conn = sqlite3.connect('shein_orders_final.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT 
                    name, phone, address, orders_count, total_spent, 
                    last_order_date, created_at, notes
                FROM customers
                ORDER BY total_spent DESC
            ''')
            
            customers_data = cursor.fetchall()
            conn.close()
            
            if not customers_data:
                return {"success": False, "message": "لا توجد عملاء للتصدير"}
            
            # إنشاء أو فتح الجدول
            spreadsheet = self.create_or_get_spreadsheet(spreadsheet_title, share_email)
            if not spreadsheet:
                return {"success": False, "message": "فشل في إنشاء جدول Google Sheets"}
            
            # إعداد ورقة العمل
            try:
                worksheet = spreadsheet.sheet1
                worksheet.clear()
            except:
                worksheet = spreadsheet.add_worksheet(title="Customers", rows="1000", cols="10")
            
            # إعداد العناوين
            headers = [
                "اسم العميل", "رقم الهاتف", "العنوان", "عدد الطلبات",
                "إجمالي المبلغ", "آخر طلب", "تاريخ التسجيل", "ملاحظات"
            ]
            
            # كتابة العناوين
            worksheet.insert_row(headers, 1)
            
            # تنسيق العناوين
            worksheet.format('A1:H1', {
                "backgroundColor": {"red": 0.4, "green": 0.7, "blue": 0.4},
                "textFormat": {"foregroundColor": {"red": 1, "green": 1, "blue": 1}, "bold": True},
                "horizontalAlignment": "CENTER"
            })
            
            # كتابة البيانات
            rows_data = []
            for customer in customers_data:
                row = [str(cell) if cell is not None else "" for cell in customer]
                rows_data.append(row)
            
            if rows_data:
                worksheet.insert_rows(rows_data, 2)
            
            # تنسيق الأعمدة
            worksheet.format('A:H', {"textFormat": {"fontFamily": "Arial"}})
            worksheet.format('E:E', {"numberFormat": {"type": "CURRENCY", "pattern": "$#,##0.00"}})
            
            # ضبط عرض الأعمدة
            worksheet.columns_auto_resize(0, 7)
            
            spreadsheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet.id}"
            
            return {
                "success": True,
                "message": f"تم تصدير {len(customers_data)} عميل إلى Google Sheets بنجاح",
                "spreadsheet_url": spreadsheet_url,
                "spreadsheet_id": spreadsheet.id,
                "records_count": len(customers_data)
            }
            
        except Exception as e:
            print(f"❌ خطأ في تصدير العملاء: {e}")
            return {"success": False, "message": f"خطأ في التصدير: {str(e)}"}
    
    def import_orders_from_sheets(self, spreadsheet_url: str) -> Dict:
        """استيراد الطلبات من Google Sheets"""
        try:
            if not self.client:
                if not self.authenticate():
                    return {"success": False, "message": "فشل في التحقق من Google Sheets"}
            
            # استخراج معرف الجدول من الرابط
            if "/spreadsheets/d/" in spreadsheet_url:
                spreadsheet_id = spreadsheet_url.split("/spreadsheets/d/")[1].split("/")[0]
            else:
                spreadsheet_id = spreadsheet_url
            
            # فتح الجدول
            spreadsheet = self.client.open_by_key(spreadsheet_id)
            worksheet = spreadsheet.sheet1
            
            # قراءة البيانات
            all_records = worksheet.get_all_records()
            
            if not all_records:
                return {"success": False, "message": "لا توجد بيانات في الجدول"}
            
            # الاتصال بقاعدة البيانات
            conn = sqlite3.connect('shein_orders_final.db')
            cursor = conn.cursor()
            
            imported_count = 0
            skipped_count = 0
            errors = []
            
            for record in all_records:
                try:
                    # التحقق من وجود الطلب
                    order_id = record.get('رقم الطلب', '')
                    if not order_id:
                        continue
                    
                    cursor.execute('SELECT COUNT(*) FROM orders WHERE order_id = ?', (order_id,))
                    if cursor.fetchone()[0] > 0:
                        skipped_count += 1
                        continue
                    
                    # إدراج الطلب الجديد
                    cursor.execute('''
                        INSERT INTO orders (
                            order_id, customer_name, phone_number, address,
                            cart_value_usd, shipping_cost, total_cost, payment_status,
                            down_payment, remaining_amount, status, tracking_number,
                            notes, created_at
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        order_id,
                        record.get('اسم العميل', ''),
                        record.get('رقم الهاتف', ''),
                        record.get('العنوان', ''),
                        float(record.get('قيمة السلة (USD)', 0)),
                        float(record.get('رسوم الشحن', 0)),
                        float(record.get('الإجمالي', 0)),
                        record.get('حالة الدفع', 'pending'),
                        float(record.get('المبلغ المدفوع', 0)),
                        float(record.get('المبلغ المتبقي', 0)),
                        record.get('حالة الطلب', 'received'),
                        record.get('رقم التتبع', ''),
                        record.get('ملاحظات', ''),
                        record.get('تاريخ الإنشاء', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
                    ))
                    
                    imported_count += 1
                    
                except Exception as e:
                    errors.append(f"خطأ في الطلب {order_id}: {str(e)}")
                    continue
            
            conn.commit()
            conn.close()
            
            return {
                "success": True,
                "message": f"تم استيراد {imported_count} طلب، تم تخطي {skipped_count} طلب موجود",
                "imported_count": imported_count,
                "skipped_count": skipped_count,
                "errors": errors
            }
            
        except Exception as e:
            print(f"❌ خطأ في استيراد الطلبات: {e}")
            return {"success": False, "message": f"خطأ في الاستيراد: {str(e)}"}
    
    def sync_orders_to_sheets(self, spreadsheet_url: str, sync_mode: str = "update") -> Dict:
        """مزامنة الطلبات مع Google Sheets"""
        try:
            if not self.client:
                if not self.authenticate():
                    return {"success": False, "message": "فشل في التحقق من Google Sheets"}
            
            # استخراج معرف الجدول
            if "/spreadsheets/d/" in spreadsheet_url:
                spreadsheet_id = spreadsheet_url.split("/spreadsheets/d/")[1].split("/")[0]
            else:
                spreadsheet_id = spreadsheet_url
            
            # فتح الجدول
            spreadsheet = self.client.open_by_key(spreadsheet_id)
            worksheet = spreadsheet.sheet1
            
            # الحصول على البيانات المحدثة
            conn = sqlite3.connect('shein_orders_final.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT 
                    o.order_id, o.customer_name, o.phone_number, o.address,
                    o.cart_value_usd, o.shipping_cost, o.total_cost, o.payment_status,
                    o.down_payment, o.remaining_amount, o.status, o.tracking_number,
                    o.notes, o.created_at,
                    COALESCE(p.payment_method, '') as payment_method,
                    COALESCE(p.payment_date, '') as payment_date
                FROM orders o
                LEFT JOIN payments p ON o.order_id = p.order_id
                ORDER BY o.created_at DESC
            ''')
            
            orders_data = cursor.fetchall()
            conn.close()
            
            if sync_mode == "replace":
                # استبدال كامل للبيانات
                worksheet.clear()
                
                # إعداد العناوين
                headers = [
                    "رقم الطلب", "اسم العميل", "رقم الهاتف", "العنوان",
                    "قيمة السلة (USD)", "رسوم الشحن", "الإجمالي", "حالة الدفع",
                    "المبلغ المدفوع", "المبلغ المتبقي", "حالة الطلب", "رقم التتبع",
                    "ملاحظات", "تاريخ الإنشاء", "طريقة الدفع", "تاريخ الدفع"
                ]
                
                worksheet.insert_row(headers, 1)
                
                # كتابة البيانات
                rows_data = []
                for order in orders_data:
                    row = [str(cell) if cell is not None else "" for cell in order]
                    rows_data.append(row)
                
                if rows_data:
                    worksheet.insert_rows(rows_data, 2)
                
            elif sync_mode == "update":
                # تحديث البيانات الموجودة فقط
                existing_records = worksheet.get_all_records()
                existing_order_ids = [record.get('رقم الطلب', '') for record in existing_records]
                
                # البحث عن البيانات المحدثة
                updated_count = 0
                for i, order in enumerate(orders_data, start=2):
                    order_id = order[0]
                    if order_id in existing_order_ids:
                        # تحديث الصف الموجود
                        row_index = existing_order_ids.index(order_id) + 2
                        row_data = [str(cell) if cell is not None else "" for cell in order]
                        
                        # تحديث البيانات
                        for col_index, value in enumerate(row_data, start=1):
                            worksheet.update_cell(row_index, col_index, value)
                        
                        updated_count += 1
                
                return {
                    "success": True,
                    "message": f"تم تحديث {updated_count} طلب في Google Sheets",
                    "updated_count": updated_count
                }
            
            # تنسيق الجدول
            worksheet.format('A1:P1', {
                "backgroundColor": {"red": 0.2, "green": 0.4, "blue": 0.8},
                "textFormat": {"foregroundColor": {"red": 1, "green": 1, "blue": 1}, "bold": True}
            })
            
            spreadsheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet.id}"
            
            return {
                "success": True,
                "message": f"تم مزامنة {len(orders_data)} طلب مع Google Sheets بنجاح",
                "spreadsheet_url": spreadsheet_url,
                "sync_mode": sync_mode,
                "records_count": len(orders_data)
            }
            
        except Exception as e:
            print(f"❌ خطأ في مزامنة الطلبات: {e}")
            return {"success": False, "message": f"خطأ في المزامنة: {str(e)}"}
    
    def get_spreadsheet_info(self, spreadsheet_url: str) -> Dict:
        """الحصول على معلومات الجدول"""
        try:
            if not self.client:
                if not self.authenticate():
                    return {"success": False, "message": "فشل في التحقق من Google Sheets"}
            
            # استخراج معرف الجدول
            if "/spreadsheets/d/" in spreadsheet_url:
                spreadsheet_id = spreadsheet_url.split("/spreadsheets/d/")[1].split("/")[0]
            else:
                spreadsheet_id = spreadsheet_url
            
            # فتح الجدول
            spreadsheet = self.client.open_by_key(spreadsheet_id)
            worksheet = spreadsheet.sheet1
            
            # الحصول على المعلومات
            all_records = worksheet.get_all_records()
            
            return {
                "success": True,
                "title": spreadsheet.title,
                "worksheet_title": worksheet.title,
                "records_count": len(all_records),
                "last_updated": worksheet.updated,
                "spreadsheet_url": f"https://docs.google.com/spreadsheets/d/{spreadsheet.id}"
            }
            
        except Exception as e:
            print(f"❌ خطأ في الحصول على معلومات الجدول: {e}")
            return {"success": False, "message": f"خطأ في الوصول للجدول: {str(e)}"}

# إنشاء مثيل عام للاستخدام
sheets_manager = GoogleSheetsManager()
