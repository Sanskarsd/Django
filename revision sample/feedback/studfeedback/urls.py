from django.urls import path
from . import views

app_name = 'feedback'

urlpatterns = [
    path('', views.index, name='index'),
    path('input/', views.Input.as_view(), name='get-feedback'),
    path('output/', views.ListFeedback.as_view(), name='all-feedback'),
    path('output/<int:pk>/', views.CourseFeedback, name='course-feedback'),
]