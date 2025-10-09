from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from doctors.models import Doctor
from appointments.models import Appointment
from datetime import date

class DoctorDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'doctors/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        doctor = Doctor.objects.get(user=self.request.user)

        appointments = Appointment.objects.filter(
            doctor=doctor,
            date__gte=date.today(),
            status__in=['Scheduled', 'Rescheduled']
        ).select_related('patient').order_by('date', 'time')

        context['appointments'] = appointments
        context['doctor'] = doctor
        return context