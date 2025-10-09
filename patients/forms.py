from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class PatientRegistrationForm(UserCreationForm):
    # Patient's full name
    name = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Full Name',
        'class': 'form-control',
        'autocomplete': 'name'
    }))

    # Date of birth (used instead of age)
    dob = forms.DateField(widget=forms.DateInput(attrs={
        'type': 'date',
        'class': 'form-control',
        'autocomplete': 'bday'
    }))

    # Gender selection (optional)
    gender = forms.ChoiceField(
        choices=[('', 'Select Gender'), ('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')],
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    # Patient's phone number
    phone = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Phone Number',
        'class': 'form-control',
        'autocomplete': 'tel'
    }))

    # Address field (multi-line)
    address = forms.CharField(widget=forms.Textarea(attrs={
        'placeholder': 'Address',
        'class': 'form-control',
        'rows': 2
    }))

    # City name
    city = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'City',
        'class': 'form-control'
    }))

    # State name
    state = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'State',
        'class': 'form-control'
    }))

    # Postal code
    pin_code = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'PIN Code',
        'class': 'form-control'
    }))

    # Country name
    country = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Country',
        'class': 'form-control'
    }))

    # Email used for login and communication
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email',
        'autocomplete': 'email'
    }))

    # Password field (handled by UserCreationForm)
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password',
        'autocomplete': 'new-password'
    }))

    # Confirm password field
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm Password',
        'autocomplete': 'new-password'
    }))

    class Meta(UserCreationForm.Meta):  # type: ignore
        model = User  # Custom user model
        fields = ['email', 'password1', 'password2']  # Only user fields handled here