from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from appointments.models import Appointment
from patients.models import Patient

class AppointmentHistoryView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/appointment_history.html'
    context_object_name = 'appointments'

    def get_queryset(self):
        try:
            patient = Patient.objects.get(user=self.request.user)
            return Appointment.objects.filter(patient=patient).order_by('-date', '-time')
        except Patient.DoesNotExist:
            return Appointment.objects.none()