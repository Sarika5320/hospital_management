from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from doctors.models import Doctor
from adminpanel.forms import DoctorForm

class DoctorListView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'adminpanel/doctors/list.html'
    context_object_name = 'doctors'
    ordering = ['name']

class DoctorCreateView(LoginRequiredMixin, CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'adminpanel/doctors/form.html'
    success_url = reverse_lazy('adminpanel:doctor-list')

class DoctorUpdateView(LoginRequiredMixin, UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'adminpanel/doctors/form.html'
    success_url = reverse_lazy('adminpanel:doctor-list')

class DoctorDeleteView(LoginRequiredMixin, DeleteView):
    model = Doctor
    template_name = 'adminpanel/doctors/confirm_delete.html'
    success_url = reverse_lazy('adminpanel:doctor-list')