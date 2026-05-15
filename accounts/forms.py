from django import forms
from .models import Company,Profile
class Sign(forms.Form):
   name=forms.CharField(max_length=50)
   email=forms.EmailField()
   password=forms.CharField(max_length=50)

