from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth import get_user_model
from ..models import Patient
from ..forms import PatientRegistrationForm

User = get_user_model()

class PatientRegisterView(FormView):
    template_name = 'patients/register.html'
    form_class = PatientRegistrationForm
    success_url = reverse_lazy('accounts:login')

    def form_valid(self, form):
        # Extract cleaned data
        name = form.cleaned_data.get('name')
        email = form.cleaned_data.get('email')
        password = form.cleaned_data.get('password1')  # from UserCreationForm

        # Create user — pass name as username
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )
        user.role = 'patient'  # type: ignore
        user.save()

        # Create patient profile
        Patient.objects.create(
            user=user,
            name=name,
            dob=form.cleaned_data.get('dob'),
            gender=form.cleaned_data.get('gender'),
            phone=form.cleaned_data.get('phone'),
            address=form.cleaned_data.get('address'),
            city=form.cleaned_data.get('city'),
            state=form.cleaned_data.get('state'),
            pin_code=form.cleaned_data.get('pin_code'),
            country=form.cleaned_data.get('country')
        )

        messages.success(self.request, "Registration successful. You can now log in.")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Oops! Please correct the errors below.")
        return super().form_invalid(form)