from django.db import models
from datetime import datetime
from django.contrib.auth.models import User

# Create your models here.
class Company(models.Model):
    name=models.CharField(max_length=50)
    created_at=models.DateTimeField(default=datetime.now)

    def __str__(self):
        return self.name

class Profile(models.Model):
    role_choices=[
        ('admin','Admin'),
        ('delegate','Delegate')
    ]
    regions=[
        ('hama','hama'),
        ('homs','homs'),
        ('damascus','damascus'),
        ('aleppo','Aleppo')
    ]
    status=[
        ('Active','Active'),
        ('On Visit','On Visit'),
        ('Off Duty','Off Duty'),
    ]

    user=models.OneToOneField(User,on_delete=models.CASCADE)
    company=models.ForeignKey(Company,on_delete=models.CASCADE,null=True,blank=True)
    role=models.CharField(max_length=50,choices=role_choices,default='admin',null=True,blank=True)
    region=models.CharField(max_length=50,null=True,blank=True,choices=regions)
    status=models.CharField(max_length=50,choices=status,default='Active')
    phone=models.TextField(max_length=50)

# class ADele(models.Model):
#     user=models.OneToOneField(User)