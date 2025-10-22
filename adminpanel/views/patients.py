from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from patients.models import Patient
from patients.forms import PatientRegistrationForm


class AdminPatientListView(ListView):
    model = Patient
    template_name = 'adminpanel/patients/list.html'
    context_object_name = 'patients'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


class AdminPatientDetailView(DetailView):
    model = Patient
    template_name = 'adminpanel/patients/detail.html'
    context_object_name = 'patient'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


class AdminPatientCreateView(CreateView):
    model = Patient
    form_class = PatientRegistrationForm
    template_name = 'adminpanel/patients/form.html'
    success_url = reverse_lazy('adminpanel:patient-list')

    def form_valid(self, form):
        messages.success(self.request, "Patient registered successfully.")
        return super().form_valid(form)


class AdminPatientUpdateView(UpdateView):
    model = Patient
    form_class = PatientRegistrationForm
    template_name = 'adminpanel/patients/form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context

    def get_success_url(self):
        messages.success(self.request, "Patient updated successfully.")
        return reverse('adminpanel:patient-detail', kwargs={'pk': self.object.pk})  # type: ignore


class AdminPatientDeleteView(DeleteView):
    model = Patient
    template_name = 'adminpanel/patients/confirm_delete.html'
    success_url = reverse_lazy('adminpanel:patient-list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Patient deleted successfully.")
        return super().delete(request, *args, **kwargs)