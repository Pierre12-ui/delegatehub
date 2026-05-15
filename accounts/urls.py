from django.urls import path
from . import views

urlpatterns=[
    path('',views.Signup,name='signup'),
    path('login',views.Login,name='login'),
    path('add_delegate',views.add_delegate,name='add_delegate')
]
