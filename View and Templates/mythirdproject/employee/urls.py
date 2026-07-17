from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('employee/', views.employee),
    path('salary/', views.salary),
    path('department/', views.department),
    path('attendance/', views.attendance),
]