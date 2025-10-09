from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from patients.models import Patient
from adminpanel.forms import PatientForm

class PatientListView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'adminpanel/patients/list.html'
    context_object_name = 'patients'
    ordering = ['-created_at']

class PatientCreateView(LoginRequiredMixin, CreateView):
    model = Patient
    form_class = PatientForm
    template_name = 'adminpanel/patients/form.html'
    success_url = reverse_lazy('adminpanel:patient-list')

class PatientUpdateView(LoginRequiredMixin, UpdateView):
    model = Patient
    form_class = PatientForm
    template_name = 'adminpanel/patients/form.html'
    success_url = reverse_lazy('adminpanel:patient-list')

class PatientDeleteView(LoginRequiredMixin, DeleteView):
    model = Patient
    template_name = 'adminpanel/patients/confirm_delete.html'
    success_url = reverse_lazy('adminpanel:patient-list')