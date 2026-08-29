from django import forms
from .models import GetInTouch

class ContactForm(forms.ModelForm):
    class Meta:
        model = GetInTouch
        fields = ['name', 'email', 'message']
