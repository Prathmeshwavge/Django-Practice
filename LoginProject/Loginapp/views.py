from django.shortcuts import render
from . models import UserInfo

# Create your views here.
def GetCreateuserpage(request):
    return render(request, 'createuser.html')

def Createuser(request):
    uname = request.GET['uname']
    passwd = request.GET['password']
    mobno = request.GET['mobno']

    UserInfo.objects.create(
        username = uname,
        password = passwd,
        mobile_no = mobno
    )


    return render(request, 'createuser.html',{'msg':'user create successfully'})