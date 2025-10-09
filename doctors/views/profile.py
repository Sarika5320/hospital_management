from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from doctors.models import Doctor

class DoctorProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'doctors/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['doctor'] = get_object_or_404(Doctor, user=self.request.user)
        return context