from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('students/', views.students),
    path('teachers/', views.teachers),
    path('courses/', views.courses),
    path('library/', views.library),
]