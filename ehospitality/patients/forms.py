from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['user', 'phone', 'address', 'dob', 'medical_history']
