from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Patient

class PatientRegistrationForm(UserCreationForm):
    # Patient-specific fields
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder': 'Full Name'}))
    dob = forms.DateField(widget=forms.DateInput(attrs={
        'type': 'date',
        'class': 'form-control',
        'placeholder': 'Date of Birth'
    }))
    gender = forms.ChoiceField(choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')],
                               widget=forms.Select(attrs={'placeholder': 'Select Gender'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder': 'Email Address'}))
    phone = forms.CharField(max_length=15, widget=forms.TextInput(attrs={'placeholder': 'Phone Number'}))
    address = forms.CharField(widget=forms.Textarea(attrs={'placeholder': 'Residential Address'}))
    city = forms.CharField(max_length=50, initial='', widget=forms.TextInput(attrs={'placeholder': 'City'}))
    state = forms.CharField(max_length=50, initial='', widget=forms.TextInput(attrs={'placeholder': 'State'}))
    pin_code = forms.CharField(max_length=20, initial='', widget=forms.TextInput(attrs={'placeholder': 'PIN Code'}))
    country = forms.CharField(max_length=50, initial='', widget=forms.TextInput(attrs={'placeholder': 'Country'}))

    class Meta(UserCreationForm.Meta):# type: ignore

        model = User
        fields = ['username', 'password1', 'password2',
                  'name', 'dob', 'gender', 'email', 'phone',
                  'address', 'city', 'state', 'pin_code', 'country']