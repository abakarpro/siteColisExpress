from django import forms
from django.forms.models import ModelForm
from .models import Parcel

class RegisterParcelForm(ModelForm):
    class Meta:
        model = Parcel
        fields = ["description", "address_dep", "address_arr", "weight" ]

        
    

