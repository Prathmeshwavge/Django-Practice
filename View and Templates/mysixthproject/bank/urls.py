from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('account/', views.account),
    path('deposit/', views.deposit),
    path('withdraw/', views.withdraw),
    path('balance/', views.balance),
]
