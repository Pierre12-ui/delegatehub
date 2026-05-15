from django.urls import path
from . import views

urlpatterns=[
    path('',views.admindashboard,name='adminDashboard'),
    path('delegatemanagement',views.delegatemanagement,name='delegateManagement'),
    path('task',views.tasks,name='task')
    
]