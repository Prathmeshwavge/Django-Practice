from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('books/', views.books),
    path('members/', views.members),
    path('issue/', views.issue),
    path('returns/', views.returns),
]