from django import forms
from patients.models import Patient
from doctors.models import Doctor

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            'user', 'name', 'dob', 'gender', 'phone', 'address',
            'city', 'state', 'pin_code', 'country'
        ]
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field not in ['gender', 'dob', 'address']:
                self.fields[field].widget.attrs.update({'class': 'form-control'})
            self.fields[field].required = field != 'gender'  # gender optional


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = [
            'user', 'name', 'specialization', 'department',
            'phone', 'experience', 'fee', 'is_active'
        ]
        widgets = {
            'department': forms.Select(attrs={'class': 'form-select'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field not in ['department', 'is_active']:
                self.fields[field].widget.attrs.update({'class': 'form-control'})
            self.fields[field].required = True