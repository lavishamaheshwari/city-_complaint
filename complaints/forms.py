from django import forms
from .models import Complaint

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = [
            'name',
            'description',
            'contact_number',
            'email',
            'department',
            'urgency',
            'photo',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
