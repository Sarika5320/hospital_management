from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from patients.models import Patient


User = get_user_model()

class PatientRegistrationForm(UserCreationForm):
    name = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Full Name',
        'class': 'form-control',
        'autocomplete': 'name'
    }))
    dob = forms.DateField(widget=forms.DateInput(attrs={
        'type': 'date',
        'class': 'form-control',
        'autocomplete': 'bday'
    }))
    gender = forms.ChoiceField(
        choices=[('', 'Select Gender'), ('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')],
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    phone = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Phone Number',
        'class': 'form-control',
        'autocomplete': 'tel'
    }))
    address = forms.CharField(widget=forms.Textarea(attrs={
        'placeholder': 'Address',
        'class': 'form-control',
        'rows': 2
    }))
    city = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'City',
        'class': 'form-control'
    }))
    state = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'State',
        'class': 'form-control'
    }))
    pin_code = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'PIN Code',
        'class': 'form-control'
    }))
    country = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Country',
        'class': 'form-control'
    }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email',
        'autocomplete': 'email'
    }))
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password',
        'autocomplete': 'new-password'
    }))
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm Password',
        'autocomplete': 'new-password'
    }))

    class Meta(UserCreationForm.Meta):  # type: ignore
        model = User
        fields = ['email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            Patient.objects.create(
                user=user,
                name=self.cleaned_data['name'],
                dob=self.cleaned_data['dob'],
                gender=self.cleaned_data['gender'],
                phone=self.cleaned_data['phone'],
                address=self.cleaned_data['address'],
                city=self.cleaned_data['city'],
                state=self.cleaned_data['state'],
                pin_code=self.cleaned_data['pin_code'],
                country=self.cleaned_data['country']
            )
        return user
    


class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['full_name', 'phone', 'address', 'dob', 'gender']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }