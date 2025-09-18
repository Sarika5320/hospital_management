from django.views.generic import CreateView, UpdateView, DeleteView, ListView
from .models import Appointment
from .forms import AppointmentForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from patients.models import Patient

class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/book.html'
    success_url = reverse_lazy('appointments:list')

    def form_valid(self, form):
        try:
            form.instance.patient = Patient.objects.get(user=self.request.user)
        except Patient.DoesNotExist:
            messages.error(self.request, " Patient profile not found.")
            return self.form_invalid(form)

        form.instance.status = 'Scheduled'
        messages.success(self.request, "Appointment booked successfully!")
        return super().form_valid(form)

class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/reschedule.html'
    success_url = reverse_lazy('appointments:list')

    def form_valid(self, form):
        form.instance.status = 'Rescheduled'
        messages.info(self.request, "Appointment rescheduled.")
        return super().form_valid(form)

class AppointmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'appointments/cancel.html'
    success_url = reverse_lazy('appointments:list')

    def delete(self, request, *args, **kwargs):
        messages.warning(self.request, "Appointment cancelled.")
        return super().delete(request, *args, **kwargs)
class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/list.html'
    context_object_name = 'appointments'

    def get_queryset(self):
        try:
            patient = Patient.objects.get(user=self.request.user)
            return Appointment.objects.filter(patient=patient).order_by('-date', '-time')
        except Patient.DoesNotExist:
            return Appointment.objects.none()  # Return empty queryset if no profile found
