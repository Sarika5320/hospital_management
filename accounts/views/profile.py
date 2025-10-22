from django.views.generic import TemplateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from patients.models import Patient

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "accounts/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        try:
            patient = Patient.objects.get(user=user)
        except Patient.DoesNotExist:
            patient = None
        context.update({
            "user": user,
            "patient": patient,
        })
        return context

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Patient
    template_name = "patients/partials/form.html"
    fields = [
        "full_name", "dob", "gender", "phone", "address",
        "city", "state", "pin_code", "country", "department"
    ]

    def get_object(self):
        return Patient.objects.get(user=self.request.user)

    def get_success_url(self):
        return reverse_lazy("accounts:profile")