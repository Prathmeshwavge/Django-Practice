from django.urls import path
from . import views


urlpatterns = [
    path("getcreatepage/",views.GetCreateuserpage),
    path("createuser/", views.Createuser, name = 'createuser')
]
