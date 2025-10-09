from django.views.generic import UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.utils import timezone
from django.shortcuts import redirect
from appointments.models import Appointment
from appointments.forms import AppointmentForm

class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/reschedule.html'
    success_url = reverse_lazy('appointments:list')

    def dispatch(self, request, *args, **kwargs):
        appointment: Appointment = self.get_object()#type: ignore
        if appointment.date < timezone.now().date():#type: ignore
            messages.error(request, "Past appointments cannot be rescheduled.")
            return redirect('appointments:list')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        existing = Appointment.objects.filter(
            doctor=form.instance.doctor,
            date=form.instance.date,
            time=form.instance.time,
            status__in=['Scheduled', 'Rescheduled']
        ).exclude(pk=form.instance.pk)
        if existing.exists():
            messages.error(self.request, "This slot is already booked.")
            return self.form_invalid(form)

        form.instance.status = 'Rescheduled'
        messages.info(self.request, "Appointment rescheduled.")
        return super().form_valid(form)