from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.shortcuts import redirect

from appointments.models import Appointment

class AppointmentCancelView(LoginRequiredMixin, View):
    def post(self, request, pk):
        appointment = get_object_or_404(Appointment, pk=pk, patient__user=request.user)
        appointment.status = 'Cancelled'
        appointment.save()
        messages.warning(request, "Appointment cancelled.")
        return redirect('appointments:appointment_history')