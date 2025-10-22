from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from doctors.models import Doctor
from django.urls import reverse_lazy, reverse
from doctors.forms import DoctorForm
from django.contrib import messages


class AdminDoctorListView(ListView):
    model = Doctor
    template_name = 'adminpanel/doctors.html'
    context_object_name = 'doctors'

    def get_queryset(self):
        return Doctor.objects.exclude(full_name__isnull=True).exclude(email__isnull=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        context['page_title'] = "Manage Doctors"
        return context


class AdminDoctorDetailView(DetailView):
    model = Doctor
    template_name = 'doctors/doctor/detail.html'
    context_object_name = 'doctor'


class AdminDoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor/form.html'

    def form_valid(self, form):
        messages.success(self.request, "Doctor added successfully.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        context['custom_fields'] = [
            "available_days",
            "available_time_slots",
            "photo",
            "bio",
            "is_active"
        ]
        return context

    def get_success_url(self):
        return reverse('adminpanel:doctor-detail', kwargs={'pk': self.object.pk})  # type: ignore



class AdminDoctorUpdateView(UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor/form.html'

    def form_valid(self, form):
        messages.success(self.request, "Doctor updated successfully.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('adminpanel:doctor-detail', kwargs={'pk': self.object.pk}) # type: ignore


class AdminDoctorDeleteView(DeleteView):
    model = Doctor
    template_name = 'doctors/adminpanel/confirm_delete.html'
    success_url = reverse_lazy('adminpanel:doctor-list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Doctor deleted successfully.")
        return super().delete(request, *args, **kwargs)