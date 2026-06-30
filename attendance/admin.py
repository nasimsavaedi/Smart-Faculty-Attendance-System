from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Course, AttendanceRecord, Ticket

# سفارشی‌سازی نمایش یوزرها در پنل ادمین
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('اطلاعات اختصاصی سیستم حضور و غیاب', {'fields': ('role', 'national_id', 'phone_number')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('اطلاعات اختصاصی سیستم حضور و غیاب', {'fields': ('role', 'national_id', 'phone_number')}),
    )

# ثبت مدل‌ها در پنل ادمین
admin.site.register(User, CustomUserAdmin)
admin.site.register(Course)
admin.site.register(AttendanceRecord)
admin.site.register(Ticket)