from django.urls import path
from . import views

from django.contrib.auth import views as auth_views


urlpatterns = [

    path(
        '',
        views.register,
        name='register'
    ),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'upload/',
        views.upload_certificate,
        name='upload'
    ),

    path(
        'verify/',
        views.verify_certificate,
        name='verify'
    ),
]