from django import forms
from .models import studentinformation

class studentforms(forms.ModelForm):
    class Meta:
        model=studentinformation
        fields=["name","email","password"]
        
        widgets = {
            'name':forms.TextInput(attrs={'class':'form-control'}),
            'email':forms.EmailInput(attrs={'class':'form-control'}),
            'password':forms.TextInput(attrs={'class':'form-control'})
                
        }