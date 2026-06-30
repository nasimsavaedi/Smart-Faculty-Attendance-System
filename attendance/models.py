from django.db import migrations, models
from django.contrib.auth.models import AbstractUser

# ۱. جدول کاربران (توسعه یوزر پیش‌فرض جنگو برای اضافه کردن نقش و اطلاعات استاد)
class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'ادمین'),
        ('professor', 'استاد'),
        ('support', 'پشتیبان'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='professor', verbose_name="نقش")
    national_id = models.CharField(max_length=10, unique=True, null=True, blank=True, verbose_name="کد ملی")
    phone_number = models.CharField(max_length=11, null=True, blank=True, verbose_name="شماره تماس")

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"


# ۲. جدول دروس اساتید
class Course(models.Model):
    COURSE_TYPES = (
        ('online', 'مجازی'),
        ('offline', 'حضوری'),
    )
    professor = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'professor'}, verbose_name="استاد")
    name = models.CharField(max_length=100, verbose_name="نام درس")
    section = models.CharField(max_length=10, verbose_name="شماره سکشن/گروه")
    class_time = models.CharField(max_length=50, verbose_name="ساعت و روز برگزاری")
    course_type = models.CharField(max_length=10, choices=COURSE_TYPES, default='offline', verbose_name="نوع کلاس")

    def __str__(self):
        return f"{self.name} - سکشن {self.section}"


# ۳. جدول حضور و غیاب‌های ثبت شده
class AttendanceRecord(models.Model):
    METHOD_CHOICES = (
        ('location', 'لوکیشن (GPS)'),
        ('ip', 'شبکه (IP)'),
    )
    STATUS_CHOICES = (
        ('success', 'موفق'),
        ('failed', 'ناموفق'),
    )
    professor = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="استاد")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="درس")
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ و ساعت ثبت")
    method = models.CharField(max_length=10, choices=METHOD_CHOICES, verbose_name="روش تایید")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name="وضعیت")
    details = models.TextField(blank=True, null=True, verbose_name="توضیحات/خطاها")

    def __str__(self):
        return f"{self.professor.get_full_name()} - {self.course.name} - {self.get_status_display()}"


# ۴. جدول تیکت‌های پشتیبانی اساتید
class Ticket(models.Model):
    STATUS_CHOICES = (
        ('pending', 'در انتظار بررسی'),
        ('replied', 'پاسخ داده شده'),
    )
    professor = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="استاد")
    title = models.CharField(max_length=200, verbose_name="موضوع تیکت")
    message = models.TextField(verbose_name="متن درخواست")
    reply = models.TextField(blank=True, null=True, verbose_name="پاسخ پشتیبان")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name="وضعیت")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="زمان ارسال")

    def __str__(self):
        return f"تیکت {self.title} - {self.get_status_display()}"