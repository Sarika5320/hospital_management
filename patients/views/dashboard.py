from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from patients.models import Patient

class PatientDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'patients/patient-dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['patient'] = Patient.objects.get(user=self.request.user)
        except Patient.DoesNotExist:
            context['patient'] = None  # or redirect, or show onboarding message
        return context
