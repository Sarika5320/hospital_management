from django.views.generic.edit import CreateView
from .models import Patient
from .forms import PatientForm
from django.urls import reverse_lazy
from django.shortcuts import render

class PatientRegisterView(CreateView):
    model = Patient
    form_class = PatientForm
    template_name = 'patients/register.html'
    success_url = None

    def form_valid(self, form):
        form.save()
        return render(self.request, self.template_name, {
            'form': PatientForm(),   # Reset form
            'success': True             # Flag for success message
        })
