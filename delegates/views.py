from django.shortcuts import render

# Create your views here.
def delegate(request):
    return render(request,'delegates/delegates_home.html')