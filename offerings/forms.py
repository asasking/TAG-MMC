from django import forms
from .models import Offering

class OfferingForm(forms.ModelForm):
    class Meta:
        model = Offering
        fields = ['category', 'amount', 'description', 'payment_method', 'bank_name']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Kiasi cha sadaka'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Maelezo ya ziada'}),
            'payment_method': forms.Select(attrs={'class': 'form-control'}),
            'bank_name': forms.Select(attrs={'class': 'form-control'}),
        }