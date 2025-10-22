from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from records.models import MedicalRecord

class PatientMedicalRecordListView(LoginRequiredMixin, ListView):
    model = MedicalRecord
    template_name = 'records/record_list.html'
    context_object_name = 'records'

    def get_queryset(self):
        return MedicalRecord.objects.filter(patient__user=self.request.user).select_related('doctor')