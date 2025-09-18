from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    dob = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
            'placeholder': 'Date of Birth'
        })
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Override default values with empty initial values
        for field in ['city', 'state', 'pin_code', 'country']:
            self.fields[field].initial = ''
        
        # Add placeholders for all fields
        self.fields['name'].widget.attrs.update({'placeholder': 'Full Name'})
        self.fields['gender'].widget.attrs.update({'placeholder': 'Select Gender'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Email Address'})
        self.fields['phone'].widget.attrs.update({'placeholder': 'Phone Number'})
        self.fields['address'].widget.attrs.update({'placeholder': 'Residential Address'})
        self.fields['city'].widget.attrs.update({'placeholder': 'City'})
        self.fields['state'].widget.attrs.update({'placeholder': 'State'})
        self.fields['pin_code'].widget.attrs.update({'placeholder': 'PIN Code'})
        self.fields['country'].widget.attrs.update({'placeholder': 'Country'})

    class Meta:
        model = Patient
        fields = [
            'name', 'dob', 'gender', 'email', 'phone',
            'address', 'city', 'state', 'pin_code', 'country'
        ]