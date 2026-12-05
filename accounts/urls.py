from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register, name='register'),

    # FLAW 5 - Insufficient Logging:
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='accounts/login.html'),
        name='login',
    ),
    
    # FIX:
    # path(
    #     'login/',
    #     views.MonitoredLoginView.as_view(template_name='accounts/login.html'),
    #     name='login',
    # ),
    
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
