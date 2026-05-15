from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from accounts.models import Profile
from accounts import views


# Create your views here.

def delegatemanagement(request):
    
    return render(request,'dashboards/delegateManagement.html',{'delegates':User.objects.all().filter(profile__role='delegate')})


def admindashboard(request):
    total_delegates=Profile.objects.filter(role='delegate')
    if request.method=='POST':
        add_delegate=request.POST.get('add_delegate')
        if add_delegate==add_delegate:
            return redirect('add_delegate')
        
    return render(request,'dashboards/adminDashboard.html',{'total_delegates':total_delegates.count()})

def tasks(request):
    return render(request,"dashboards/task.html")