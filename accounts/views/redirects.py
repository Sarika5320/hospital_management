from django.views.generic import RedirectView

class RegisterPatientView(RedirectView):
    pattern_name = 'patients:patient-register'