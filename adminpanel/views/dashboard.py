from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from doctors.models import Doctor
from patients.models import Patient

class AdminDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'adminpanel/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['doctor_count'] = Doctor.objects.count()
        context['patient_count'] = Patient.objects.count()
        return context