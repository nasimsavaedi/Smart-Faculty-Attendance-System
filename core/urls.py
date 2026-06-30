from django.contrib import admin
from django.urls import path
from attendance import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('verify-location/', views.verify_location_view, name='verify_location'),
    path('verify-ip/', views.verify_ip_view, name='verify_ip'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout')
]