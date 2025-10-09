from django.views.generic import DetailView
from ..models import Patient


class ProfileView(DetailView):
    model = Patient
    template_name = 'patients/profile.html'
    context_object_name = 'patient'

    def get_queryset(self):
        # Optional: restrict access to authorized users only
        return Patient.objects.all()
