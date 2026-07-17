from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('doctors/', views.doctors),
    path('patients/', views.patients),
    path('appointment/', views.appointment),
    path('pharmacy/', views.pharmacy),
]