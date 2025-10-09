from django.views.generic import CreateView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.shortcuts import redirect

from appointments.models import Appointment
from appointments.forms import AppointmentForm
from patients.models import Patient
from doctors.models import Doctor

class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/book.html'
    success_url = reverse_lazy('appointments:list')

    def dispatch(self, request, *args, **kwargs):
        doctor_id = kwargs.get('doctor_id')
        if not doctor_id:
            messages.error(request, "No doctor selected for appointment.")
            return redirect('doctors:list')
        self.doctor = get_object_or_404(Doctor, pk=doctor_id)
        return super().dispatch(request, *args, **kwargs)

    def get_initial(self):
        initial = super().get_initial()
        initial['doctor'] = self.doctor
        return initial

    def form_valid(self, form):
        try:
            form.instance.patient = Patient.objects.get(user=self.request.user)
        except Patient.DoesNotExist:
            messages.error(self.request, "Patient profile not found.")
            return self.form_invalid(form)

        form.instance.doctor = self.doctor

        existing = Appointment.objects.filter(
            doctor=form.instance.doctor,
            date=form.instance.date,
            time=form.instance.time,
            status__in=['Scheduled', 'Rescheduled']
        )
        if existing.exists():
            messages.error(self.request, "This slot is already booked.")
            return self.form_invalid(form)

        form.instance.status = 'Scheduled'
        messages.success(self.request, "Appointment booked successfully!")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['doctor'] = self.doctor
        return context