from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Course, AttendanceRecord, Ticket
import math
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# ۱. ویوی صفحه لاگین (ورود اساتید)
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user) 
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'نام کاربری یا رمز عبور اشتباه است.'})
            
    return render(request, 'login.html')


# ۲. ویوی صفحه داشبورد استاد (نیاز به لاگین دارد)
@login_required(login_url='login')
def dashboard_view(request):
    courses = Course.objects.filter(professor=request.user)
    attendance_history = AttendanceRecord.objects.filter(professor=request.user).order_by('-timestamp')[:10]
    
    context = {
        'courses': courses,
        'attendance_history': attendance_history,
        'professor_name': request.user.get_full_name() or request.user.username
    }
    return render(request, 'dashboard.html', context)

# ۳. ویوی خروج از سیستم
def logout_view(request):
    logout(request)
    return redirect('login')

UNI_LAT = 31.341103
UNI_LON = 48.621257
ALLOWED_RADIUS_METERS = 300.0 
def calculate_distance(lat1, lon1, lat2, lon2):
    """فرمول هاورسین برای محاسبه فاصله دو نقطه روی زمین به متر"""
    R = 6371000 
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

@csrf_exempt
def verify_location_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            professor_lat = float(data.get('lat'))
            professor_lon = float(data.get('lon'))
            distance = calculate_distance(professor_lat, professor_lon, UNI_LAT, UNI_LON)
            if distance <= ALLOWED_RADIUS_METERS:
                return JsonResponse({'status': 'success', 'message': f'حضور تایید شد! فاصله شما تا دانشگاه: {int(distance)} متر'})
            else:
                return JsonResponse({'status': 'error', 'message': f'شما در محدوده دانشگاه نیستید! فاصله فعلی: {int(distance)} متر'})
                
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': 'داده‌های ارسالی نامعتبر است.'})
            
    return JsonResponse({'status': 'error', 'message': 'درخواست باید POST باشد.'})

ALLOWED_IPS = ['127.0.0.1', '192.168.1.1'] 

def get_client_ip(request):
    """تابع کمکی برای گرفتن IP واقعی کاربر"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

@csrf_exempt
def verify_ip_view(request):
    if request.method == 'POST':
        user_ip = get_client_ip(request)
        
        print(f"IP استاد: {user_ip}")
        if user_ip in ALLOWED_IPS:
            return JsonResponse({'status': 'success', 'message': f'حضور مجازی تایید شد! IP شما ({user_ip}) معتبر است.'})
        else:
            return JsonResponse({'status': 'error', 'message': f'خطا! IP شما ({user_ip}) با آی‌پي سامانه وادانا مطابقت ندارد.'})
            
    return JsonResponse({'status': 'error', 'message': 'درخواست باید POST باشد.'})

def logout_view(request):
    logout(request)  
    return redirect('login')