from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from .forms import Sign
from .models import Profile,Company
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout

# Create your views here.
def Signup(request):
    if request.method=="POST":
        name=request.POST.get('fullname')
        email=request.POST.get('email')
        company_name=request.POST.get('company_name')
        password=request.POST.get('password')
        regions=request.POST.get('regions')
        confirm=request.POST.get('confirm')
        phone=request.POST.get('phone')
        if confirm==password:
            print("ok")
            data=User(username=name,email=email)
            data.set_password(password)
            company=Company(name=company_name)
            profile = Profile(user=data, company=company, role='admin',region=regions,phone=phone)  # افتراض دور admin، أو أضف حقل للدور
            data.save()
            company.save()
            profile.save()
            messages.success(request,'تم انشاء الحساب بنجاح')
            return redirect('login')
        else:
            messages.error(request, "كلمه السر غير مطابقه")
    return render(request,'accounts/signup.html')

def Login(request):   
    if request.method=="POST":
        username=request.POST.get('fullname')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            role=user.profile.role
            rolef=request.POST.get('role')
            if rolef==role:
                if role == 'admin':
                    return redirect("adminDashboard")
                else:
                    return redirect("delegate")
            else:
                messages.error(request,'بيانات الدخل خاطئه')
    return render(request,'accounts/login.html')

def add_delegate(request):
    if request.method=='POST':
        delegate_name=request.POST.get('fullname')
        password=request.POST.get('password')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        region=request.POST.get('region')
        data=User(username=delegate_name,email=email)
        data.set_password(password)
        profile=Profile(user=data,phone=phone,region=region,role='delegate')
        data.save()
        profile.save()
        messages.success(request,'تم انشاء حساب المندوب بنجاح')


    return render(request,'accounts/add_delegate.html')