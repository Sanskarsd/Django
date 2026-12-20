from django.urls import path
from . import views

urlpatterns=[
    path('hello/', views.hello, name="hello"),
    path('welcome/', views.welcome, name='welcome'),
    path('error/', views.error_view, name='error'),
    path('home/', views.home, name='home'),
]