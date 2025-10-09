from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404
from django.http import Http404

from records.models import MedicalRecord
from doctors.models import Doctor
from .forms import MedicalRecordForm


# View to list medical records for the logged-in user
class MedicalRecordListView(LoginRequiredMixin, ListView):
    model = MedicalRecord
    template_name = 'records/record_list.html'
    context_object_name = 'records'

    def get_queryset(self):
        user = self.request.user

        #  If user is a doctor, show records they created
        if user.role == 'doctor':  # type: ignore
            try:
                doctor = Doctor.objects.get(user=user)
                return MedicalRecord.objects.filter(
                    doctor=doctor
                ).select_related('patient').order_by('-created_at')
            except Doctor.DoesNotExist:
                raise Http404("Doctor profile not found.")

        # If user is a patient, show their own records
        elif user.role == 'patient':  # type: ignore
            return MedicalRecord.objects.filter(
                patient__user=user
            ).select_related('doctor').order_by('-created_at')

        # For other roles, return empty queryset
        return MedicalRecord.objects.none()


#  View to create a new medical record (doctor only)
class MedicalRecordCreateView(LoginRequiredMixin, CreateView):
    model = MedicalRecord
    form_class = MedicalRecordForm
    template_name = 'records/record_form.html'
    success_url = reverse_lazy('records:my_records')  # Fallback redirect

    def form_valid(self, form):
        #  Attach the logged-in doctor to the record
        doctor = get_object_or_404(Doctor, user=self.request.user)
        form.instance.doctor = doctor

        response = super().form_valid(form)
        messages.success(self.request, "Medical record added successfully.")
        return response

    def get_success_url(self):
        # Redirect to patient profile if available
        try:
            return self.object.patient.get_absolute_url()#type:ignore
        except AttributeError:
            return reverse_lazy('records:my_records')  # Fallback if patient has no URL