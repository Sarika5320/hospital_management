from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Patient
from .forms import PatientRegistrationForm  # Use your extended form

class PatientRegisterView(FormView):
    template_name = 'patients/register.html'
    form_class = PatientRegistrationForm
    success_url = reverse_lazy('login')  # Redirect to login after registration

    def form_valid(self, form):
        user = form.save()  # Creates User with username + password

        # Create linked Patient profile using cleaned_data
        Patient.objects.create(
            user=user,
            name=form.cleaned_data['name'],
            dob=form.cleaned_data['dob'],
            gender=form.cleaned_data['gender'],
            email=form.cleaned_data['email'],
            phone=form.cleaned_data['phone'],
            address=form.cleaned_data['address'],
            city=form.cleaned_data['city'],
            state=form.cleaned_data['state'],
            pin_code=form.cleaned_data['pin_code'],
            country=form.cleaned_data['country']
        )

        messages.success(self.request, "Registration successful. You can now log in.")
        return super().form_valid(form)